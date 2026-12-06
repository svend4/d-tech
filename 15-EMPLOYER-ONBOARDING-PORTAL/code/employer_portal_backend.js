/**
 * d-tech Employer Onboarding Portal - Backend (Node.js/Express)
 * REST API for job posting, candidate sourcing, accommodation calculation
 */

const express = require('express');
const { Pool } = require('pg');
const redis = require('redis');
const axios = require('axios');
const jwt = require('jsonwebtoken');
const passport = require('passport');
const OAuth2Strategy = require('passport-google-oauth20').Strategy;

const app = express();
const PORT = process.env.PORT || 3000;

// Database connection
const pool = new Pool({
  host: process.env.DB_HOST || 'localhost',
  port: process.env.DB_PORT || 5432,
  database: process.env.DB_NAME || 'd_tech',
  user: process.env.DB_USER || 'postgres',
  password: process.env.DB_PASSWORD || 'password'
});

// Redis cache client
const redisClient = redis.createClient({
  host: process.env.REDIS_HOST || 'localhost',
  port: process.env.REDIS_PORT || 6379
});

redisClient.connect();

// Middleware
app.use(express.json());
app.use(passport.initialize());

// OAuth Configuration
passport.use(new OAuth2Strategy({
  clientID: process.env.GOOGLE_CLIENT_ID,
  clientSecret: process.env.GOOGLE_CLIENT_SECRET,
  callbackURL: '/api/v1/auth/google/callback'
}, (accessToken, refreshToken, profile, done) => {
  return done(null, profile);
}));

// ============================================================================
// AUTHENTICATION ENDPOINTS
// ============================================================================

app.get('/api/v1/auth/google',
  passport.authenticate('google', { scope: ['profile', 'email'] })
);

app.get('/api/v1/auth/google/callback',
  passport.authenticate('google', { failureRedirect: '/' }),
  (req, res) => {
    const token = jwt.sign(
      { employer_id: req.user.id, email: req.user.emails[0].value },
      process.env.JWT_SECRET || 'secret'
    );
    res.redirect(`/dashboard?token=${token}`);
  }
);

// Verify JWT token middleware
function verifyToken(req, res, next) {
  const token = req.headers['authorization']?.split(' ')[1];
  if (!token) return res.status(401).json({ error: 'No token provided' });
  
  try {
    const decoded = jwt.verify(token, process.env.JWT_SECRET || 'secret');
    req.employer_id = decoded.employer_id;
    next();
  } catch (err) {
    res.status(401).json({ error: 'Invalid token' });
  }
}

// ============================================================================
// EMPLOYER MANAGEMENT
// ============================================================================

app.post('/api/v1/employers/register', async (req, res) => {
  try {
    const { company_name, company_size, industry, contact_email, contact_name } = req.body;
    
    const result = await pool.query(
      'INSERT INTO employers (company_name, company_size, industry, primary_contact_email, primary_contact_name) VALUES ($1, $2, $3, $4, $5) RETURNING id',
      [company_name, company_size, industry, contact_email, contact_name]
    );
    
    const employer_id = result.rows[0].id;
    
    // Generate JWT token
    const token = jwt.sign(
      { employer_id, email: contact_email },
      process.env.JWT_SECRET || 'secret',
      { expiresIn: '7d' }
    );
    
    res.json({ employer_id, token, onboarding_complete: false });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.get('/api/v1/employers/me', verifyToken, async (req, res) => {
  try {
    const result = await pool.query(
      'SELECT * FROM employers WHERE id = $1',
      [req.employer_id]
    );
    res.json(result.rows[0]);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// ============================================================================
// JOB POSTING
// ============================================================================

app.post('/api/v1/jobs', verifyToken, async (req, res) => {
  try {
    const {
      job_title,
      job_description,
      location,
      employment_type,
      salary_min,
      salary_max,
      accessibility_budget,
      open_to_disabled_workers,
      preferred_disability_types,
      job_carving_eligible
    } = req.body;
    
    // Call Job Carving AI to analyze if job can be split
    let carving_eligible = job_carving_eligible;
    if (!carving_eligible) {
      try {
        const carvingResponse = await axios.post(
          `${process.env.JOB_CARVING_API}/analyze`,
          { job_description, job_title }
        );
        carving_eligible = carvingResponse.data.can_carve;
      } catch (err) {
        console.error('Job Carving AI call failed:', err);
      }
    }
    
    const result = await pool.query(
      `INSERT INTO jobs (
        employer_id, job_title, job_description, location, employment_type,
        salary_min, salary_max, accessibility_budget, open_to_disabled_workers,
        preferred_disability_types, job_carving_eligible, status
      ) VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, 'draft')
      RETURNING id`,
      [
        req.employer_id, job_title, job_description, location, employment_type,
        salary_min, salary_max, accessibility_budget, open_to_disabled_workers,
        preferred_disability_types, carving_eligible
      ]
    );
    
    const job_id = result.rows[0].id;
    
    // Trigger candidate sourcing asynchronously (Bull Queue)
    await scheduleMatchingEngineCall(job_id);
    
    res.json({ job_id, preview_url: `/jobs/${job_id}` });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.patch('/api/v1/jobs/:id', verifyToken, async (req, res) => {
  try {
    const { id } = req.params;
    const { status, ...updates } = req.body;
    
    if (status === 'published' && updates.status !== 'published') {
      // Trigger candidate sourcing
      await scheduleMatchingEngineCall(id);
    }
    
    const fields = Object.keys(updates);
    const values = Object.values(updates);
    values.push(id);
    
    const query = `UPDATE jobs SET ${fields.map((f, i) => `${f} = $${i+1}`).join(', ')}, updated_at = NOW() WHERE id = $${fields.length + 1} RETURNING *`;
    
    const result = await pool.query(query, values);
    res.json(result.rows[0]);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.get('/api/v1/jobs/:id', async (req, res) => {
  try {
    const { id } = req.params;
    const result = await pool.query('SELECT * FROM jobs WHERE id = $1', [id]);
    res.json(result.rows[0]);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// ============================================================================
// CANDIDATE SOURCING
// ============================================================================

app.get('/api/v1/jobs/:id/candidates', verifyToken, async (req, res) => {
  try {
    const { id } = req.params;
    
    // Check Redis cache first
    const cached = await redisClient.get(`job_candidates:${id}`);
    if (cached) {
      return res.json(JSON.parse(cached));
    }
    
    // Get job details
    const jobResult = await pool.query('SELECT * FROM jobs WHERE id = $1', [id]);
    const job = jobResult.rows[0];
    
    // Call Skill Matching Engine
    const matchingResponse = await axios.post(
      `${process.env.MATCHING_ENGINE_API}/match-jobs`,
      {
        job_id: id,
        job_title: job.job_title,
        job_description: job.job_description,
        required_skills: [],  // Would parse from job description
        disabled_candidate_pool_only: true
      }
    );
    
    const candidates = matchingResponse.data.candidates || [];
    
    // Cache for 24 hours
    await redisClient.setEx(`job_candidates:${id}`, 86400, JSON.stringify(candidates));
    
    res.json({ job_id: id, candidates_count: candidates.length, candidates });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.post('/api/v1/jobs/:id/contact-candidate', verifyToken, async (req, res) => {
  try {
    const { job_id } = req.params;
    const { candidate_id, message_text } = req.body;
    
    // Store message in database (would integrate with d-tech messaging)
    const result = await pool.query(
      `INSERT INTO messages (sender_id, recipient_id, job_id, message_text, message_type) 
       VALUES ($1, $2, $3, $4, 'employer_to_candidate') RETURNING id`,
      [req.employer_id, candidate_id, job_id, message_text]
    );
    
    res.json({ message_id: result.rows[0].id, sent: true });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// ============================================================================
// ACCOMMODATION CALCULATION
// ============================================================================

app.post('/api/v1/accommodation/estimate', verifyToken, async (req, res) => {
  try {
    const { job_id, disability_type, accommodation_preferences } = req.body;
    
    // Get accommodation costs from database
    const result = await pool.query(
      `SELECT * FROM accommodations 
       WHERE disability_type = $1`,
      [disability_type]
    );
    
    const accommodations = result.rows;
    let total_monthly = 0;
    let total_sgb_ix_subsidy = 0;
    
    const accommodation_plan = accommodations.map(acc => {
      const monthly = acc.base_cost_monthly || 0;
      const sgb_subsidy = monthly * (acc.sgb_ix_subsidy_percent / 100);
      
      total_monthly += monthly;
      total_sgb_ix_subsidy += sgb_subsidy;
      
      return {
        accommodation: acc.accommodation_category,
        monthly_cost: monthly,
        one_time_setup: acc.one_time_setup || 0,
        sgb_ix_subsidy: sgb_subsidy,
        employer_responsibility: monthly - sgb_subsidy,
        worker_responsibility: 0,
        implementation_time: `${acc.implementation_days} days`,
        implementation_ease: acc.implementation_days <= 1 ? 'easy' : acc.implementation_days <= 7 ? 'moderate' : 'hard'
      };
    });
    
    res.json({
      job_id,
      disability_type,
      accommodation_plan,
      total_monthly_cost: total_monthly,
      total_sgb_ix_subsidy: total_sgb_ix_subsidy,
      total_employer_responsibility: total_monthly - total_sgb_ix_subsidy,
      total_worker_responsibility: 0,
      worker_personal_budget_available: 260,  // Would fetch from actual worker profile
      shortfall_exists: total_monthly > 260,
      shortfall_amount: Math.max(0, total_monthly - 260 - total_sgb_ix_subsidy),
      recommendations: [
        `Employer should apply for integration subsidy (§102 SGB IX) to cover €${total_monthly - total_sgb_ix_subsidy}/month`,
        'Consider job carving if full-time role not feasible'
      ]
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.get('/api/v1/accommodation/database', async (req, res) => {
  try {
    // Check cache first
    const cached = await redisClient.get('accommodation_database');
    if (cached) {
      return res.json(JSON.parse(cached));
    }
    
    const result = await pool.query('SELECT * FROM accommodations');
    
    // Cache for 7 days
    await redisClient.setEx('accommodation_database', 604800, JSON.stringify(result.rows));
    
    res.json({ accommodations: result.rows });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// ============================================================================
// COMPLIANCE & QUOTA TRACKING
// ============================================================================

app.get('/api/v1/compliance/quota', verifyToken, async (req, res) => {
  try {
    const result = await pool.query(
      'SELECT disability_quota_percent, ausgleichsabgabe_obligation FROM employers WHERE id = $1',
      [req.employer_id]
    );
    
    const employer = result.rows[0];
    const quota_percent = employer.disability_quota_percent || 0;
    const quota_required = 5; // 5% required by law
    const gap_positions = Math.max(0, employer.ausgleichsabgabe_obligation);
    const penalty_cost = gap_positions * 320; // €320/month per unfilled position
    
    res.json({
      current_percent: quota_percent,
      required_percent: quota_required,
      gap_percent: quota_required - quota_percent,
      gap_positions,
      monthly_penalty_cost: penalty_cost,
      annual_penalty_cost: penalty_cost * 12,
      status: quota_percent >= quota_required ? 'compliant' : 'non_compliant'
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.get('/api/v1/compliance/subsidy-opportunities', verifyToken, async (req, res) => {
  try {
    // Mock subsidy opportunities (would query real data)
    res.json({
      opportunities: [
        {
          program: 'Integration Subsidy (§102 SGB IX)',
          description: 'Employer co-funding for accommodations',
          estimated_annual_savings: 50000,
          eligibility_requirements: 'Hire 1+ disabled worker annually',
          application_link: 'https://www.arbeitsagentur.de/'
        },
        {
          program: 'Workplace Equipment Subsidy',
          description: 'Government funding for accessible office equipment',
          estimated_annual_savings: 10000,
          eligibility_requirements: 'Employer with 20+ employees',
          application_link: 'https://www.rehadat.de/'
        }
      ]
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.post('/api/v1/compliance/report', verifyToken, async (req, res) => {
  try {
    // Generate compliance report (PDF)
    // Would use library like pdfkit
    res.json({
      report_id: 'comp_' + Date.now(),
      format: 'pdf',
      report_type: 'annual_compliance',
      download_url: '/reports/compliance_2024.pdf'
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// ============================================================================
// ANALYTICS & ROI
// ============================================================================

app.get('/api/v1/jobs/:id/roi', verifyToken, async (req, res) => {
  try {
    const { id } = req.params;
    
    // Get job and accommodation costs
    const jobResult = await pool.query('SELECT * FROM jobs WHERE id = $1', [id]);
    const job = jobResult.rows[0];
    
    // Mock ROI calculation
    const accommodation_cost = job.accessibility_budget || 500;
    const sgb_ix_subsidy = accommodation_cost * 0.6; // Assume 60% covered
    const employer_responsibility = accommodation_cost - sgb_ix_subsidy;
    const salary = (job.salary_min + job.salary_max) / 2 / 12; // Monthly salary
    
    // Ausgleichsabgabe savings (avoid €320/month penalty)
    const penalty_savings = 320;
    
    res.json({
      job_id: id,
      cost_summary: {
        monthly_accommodation: accommodation_cost,
        sgb_ix_subsidy: -sgb_ix_subsidy,
        employer_net_cost: employer_responsibility,
        salary_cost: salary
      },
      benefit_analysis: {
        quota_fulfillment: 'Yes - 1 position',
        penalty_avoidance: penalty_savings,
        annual_net_benefit: (penalty_savings - employer_responsibility) * 12
      },
      payback_period: employer_responsibility > 0 ? (employer_responsibility * 12) / penalty_savings : 0,
      roi_percent: ((penalty_savings - employer_responsibility) / employer_responsibility * 100).toFixed(0)
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.get('/api/v1/analytics/hiring-dashboard', verifyToken, async (req, res) => {
  try {
    const result = await pool.query(
      `SELECT COUNT(*) as total_jobs, 
              COUNT(CASE WHEN status = 'filled' THEN 1 END) as filled_jobs
       FROM jobs WHERE employer_id = $1`,
      [req.employer_id]
    );
    
    const { total_jobs, filled_jobs } = result.rows[0];
    
    res.json({
      total_jobs,
      filled_jobs,
      open_positions: total_jobs - filled_jobs,
      success_rate: total_jobs > 0 ? (filled_jobs / total_jobs * 100).toFixed(1) : 0,
      average_time_to_hire: 45, // days
      total_accommodations_cost: 15000, // €
      sgb_ix_subsidies_captured: 9000 // €
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// ============================================================================
// HELPER FUNCTIONS
// ============================================================================

async function scheduleMatchingEngineCall(jobId) {
  // Queue job for async processing
  // Would use Bull/BullMQ in production
  console.log(`Scheduling candidate sourcing for job ${jobId}`);
}

// ============================================================================
// START SERVER
// ============================================================================

app.listen(PORT, () => {
  console.log(`Employer Portal backend running on port ${PORT}`);
});

module.exports = app;
