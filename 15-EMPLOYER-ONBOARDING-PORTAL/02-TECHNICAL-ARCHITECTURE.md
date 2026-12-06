# Technical Architecture: Employer Onboarding Portal
**React/TypeScript Frontend | Node.js/Express Backend | PostgreSQL | OAuth 2.0 SSO | AWS Deployment**

---

## Technology Stack

### Frontend
- **Framework:** React 18, TypeScript
- **UI:** Tailwind CSS, Shadcn/ui components
- **State:** Redux Toolkit, RTK Query
- **Forms:** React Hook Form, Zod validation
- **Charts:** Recharts (ROI dashboard visualizations)
- **Build:** Vite (fast builds, HMR)
- **Deployment:** AWS S3 + CloudFront

### Backend
- **Runtime:** Node.js 18+
- **Framework:** Express 4.18 (REST API)
- **Database:** PostgreSQL 14+
- **Cache:** Redis 7.0+
- **Job Queue:** Bull (accommodation estimation, candidate sourcing)
- **Auth:** OAuth 2.0 (Google, Microsoft, GitHub)
- **Email:** SendGrid or Mailgun
- **Deployment:** Docker → EKS (Kubernetes)

### DevOps
- **Containerization:** Docker
- **Orchestration:** Kubernetes (AWS EKS)
- **Cloud:** AWS (Frankfurt region for GDPR)
- **CI/CD:** GitHub Actions
- **Monitoring:** CloudWatch, Datadog

---

## System Architecture

```
┌───────────────────────────────────────────────────────────┐
│                    Frontend (React + Tailwind)             │
│  - Job posting builder                                    │
│  - Accommodation calculator                               │
│  - Candidate browser                                      │
│  - ROI dashboard                                          │
│  - Compliance tracker                                     │
└───────────────────┬─────────────────────────────────────┘
                    │ HTTPS/REST
        ┌───────────┴───────────┐
        │                       │
┌───────▼──────────────┐  ┌────▼──────────────┐
│  API Gateway (ALB)   │  │  OAuth Provider  │
│  - SSL/TLS           │  │  - Google        │
│  - Rate limiting     │  │  - Microsoft     │
│  - Request logging   │  │  - GitHub        │
└───────┬──────────────┘  └──────────────────┘
        │
┌───────▼─────────────────────────────────────────┐
│         Node.js/Express Backend                 │
│                                                 │
│  POST /api/v1/employers/register                │
│  POST /api/v1/jobs (create job posting)        │
│  GET /api/v1/jobs/:id/candidates               │
│  POST /api/v1/accommodation/estimate           │
│  GET /api/v1/compliance/quota                  │
│  GET /api/v1/jobs/:id/roi                      │
└───────┬─────────────────────────────────────────┘
        │
        ├──────────────┬──────────────┬──────────────┐
        │              │              │              │
┌───────▼──┐  ┌───────▼──────┐  ┌──▼─────────┐  ┌─▼──────────┐
│PostgreSQL│  │    Redis     │  │ Bull Queue │  │  SendGrid  │
│- Employers   │   Cache      │  │- Candidates    │  Email    │
│- Jobs        │ - Sessions   │  │- Reports       │ Notifications
│- Candidates  │ - Results    │  │- Compliance    │
└───────────┘  └──────────────┘  └────────────┘  └────────────┘
```

---

## Database Schema

### Table: employers
```sql
CREATE TABLE employers (
  id UUID PRIMARY KEY,
  company_name VARCHAR(255) NOT NULL,
  company_size INT, -- Number of employees
  industry VARCHAR(100),
  headquarters_location VARCHAR(255),
  subscription_tier VARCHAR(50), -- 'free', 'pro', 'enterprise'
  
  -- Contact info
  primary_contact_name VARCHAR(255),
  primary_contact_email VARCHAR(255),
  primary_contact_phone VARCHAR(20),
  
  -- Accessibility/Compliance
  disability_quota_percent DECIMAL(5, 2), -- Current % of disabled employees
  aus gleichsabgabe_obligation INT, -- Number of positions required for quota
  
  -- Integration
  sgb_ix_subsidy_captured DECIMAL(15, 2), -- €/year from integration subsidies
  job_carving_enabled BOOLEAN DEFAULT TRUE,
  
  -- Metadata
  created_at TIMESTAMP,
  updated_at TIMESTAMP,
  UNIQUE(company_name)
);
```

### Table: jobs
```sql
CREATE TABLE jobs (
  id UUID PRIMARY KEY,
  employer_id UUID NOT NULL REFERENCES employers(id),
  job_title VARCHAR(255),
  job_description TEXT,
  location VARCHAR(255),
  employment_type VARCHAR(50), -- 'full_time', 'part_time'
  salary_min DECIMAL(10, 2),
  salary_max DECIMAL(10, 2),
  
  -- Accessibility
  accessibility_budget DECIMAL(10, 2), -- €/month
  accessibility_notes TEXT,
  open_to_disabled_workers BOOLEAN DEFAULT FALSE,
  preferred_disability_types VARCHAR(255)[],
  
  -- Job carving
  job_carving_eligible BOOLEAN DEFAULT FALSE,
  carving_component_1_description TEXT,
  carving_component_1_percentage INT,
  carving_component_2_description TEXT,
  carving_component_2_percentage INT,
  
  -- Workflow
  status VARCHAR(50), -- 'draft', 'published', 'closed', 'filled'
  posted_at TIMESTAMP,
  filled_at TIMESTAMP,
  
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);
```

### Table: accommodations (Lookup)
```sql
CREATE TABLE accommodations (
  id SERIAL PRIMARY KEY,
  disability_type VARCHAR(100),
  accommodation_category VARCHAR(100),
  base_cost_monthly DECIMAL(10, 2),
  one_time_setup DECIMAL(10, 2),
  sgb_ix_subsidy_percent DECIMAL(5, 2),
  implementation_days INT,
  created_at TIMESTAMP,
  UNIQUE(disability_type, accommodation_category)
);
```

---

## API Endpoints

### Authentication & Onboarding
```
POST /api/v1/auth/login
  - OAuth 2.0 flow (Google/Microsoft)
  - Returns: access_token, refresh_token

POST /api/v1/employers/register
  - Create employer account
  - Input: company_name, company_size, industry, contact_info
  - Output: employer_id, onboarding_checklist

GET /api/v1/employers/me
  - Get current employer profile
```

### Job Management
```
POST /api/v1/jobs
  - Create new job posting
  - Input: title, description, accessibility_budget, etc.
  - Output: job_id, preview_url

GET /api/v1/jobs/:id
  - Get job details

PATCH /api/v1/jobs/:id
  - Update job posting

GET /api/v1/jobs/:id/candidates
  - Get sourced candidates from d-tech matching engine
  - Output: List of 5-20 qualified candidates

POST /api/v1/jobs/:id/contact-candidate
  - Send message to candidate (via d-tech messaging)
  - Input: candidate_id, message_text
```

### Accommodation Planning
```
POST /api/v1/accommodation/estimate
  - Calculate accommodation costs
  - Input: job_id, disability_type
  - Output: cost_breakdown, sgb_ix_subsidy, employer_responsibility

GET /api/v1/accommodation/database
  - Get full accommodation database
  - Output: all 40+ disability types, 50+ accommodations, costs
```

### Compliance & Reporting
```
GET /api/v1/compliance/quota
  - Get quota status
  - Output: current_%, required_%, gap_positions, penalty_cost

GET /api/v1/compliance/subsidy-opportunities
  - Identify SGB IX subsidies employer qualifies for
  - Output: eligible_programs, estimated_annual_savings

POST /api/v1/compliance/report
  - Generate compliance report (for audits, government filings)
  - Output: PDF report with:
    - Current hiring %, trends
    - Accommodation spending
    - SGB IX subsidy usage
    - Penalty status
```

### Analytics & ROI
```
GET /api/v1/jobs/:id/roi
  - Calculate ROI for specific job
  - Output: cost_summary, benefit_analysis, payback_period

GET /api/v1/analytics/hiring-dashboard
  - Overall hiring analytics
  - Output: total_hires, success_rate, accommodation_costs, benefits

GET /api/v1/analytics/compliance-dashboard
  - Compliance analytics
  - Output: quota %, penalty avoidance, subsidy capture
```

---

## Frontend Components

### JobPostingBuilder.tsx
```typescript
// Multi-step form for creating job postings
// Steps: 1) Basics, 2) Accessibility, 3) Matching, 4) Preview
// Features:
// - Auto-save to localStorage
// - Real-time validation
// - AI suggestions (job carving, accessibility)
// - Preview as worker will see it
```

### AccommodationCalculator.tsx
```typescript
// Interactive cost estimation tool
// Input: Job title, Disability type
// Output: Accommodation options + costs + SGB IX subsidy
// Features:
// - Searchable accommodation database (50+)
// - Regional cost variations (Berlin vs rural)
// - One-click "Add to job budget"
```

### CandidateBrowser.tsx
```typescript
// Browse candidates sourced from d-tech matching engine
// Features:
// - Filter by: skill match, disability type, location
// - View: Resume, match score, accommodation needs
// - Action: "Contact Candidate" (send message)
// - Track: Interview status, offer status, hired status
```

### ROIDashboard.tsx
```typescript
// Visualize accommodation costs vs benefits
// Charts:
// 1) Cost breakdown (accommodation types)
// 2) ROI analysis (cost vs Ausgleichsabgabe savings)
// 3) Payback period
// 4) Annual benefit forecast
```

### ComplianceTracker.tsx
```typescript
// Real-time quota + compliance status
// Features:
// - Current % vs target %
// - Unfilled positions (€ penalty cost)
// - SGB IX subsidy opportunities
// - Recommended hiring actions
```

---

## Integration with Other Modules

### Integration with Job Carving AI (Module 2)
```
Workflow:
1. Employer posts job → Job Posting Builder
2. Backend calls Job Carving AI API: "Can this job be carved?"
3. If yes: "60% desk work + 40% field work" suggestion shown
4. Employer decides: hire 2 people (1 desk, 1 field) or 1 person + assistant
5. Accommodation cost adjusted based on carving choice
```

### Integration with Skill Matching Engine (Module 14)
```
Workflow:
1. Employer publishes job
2. Backend triggers Matching Engine: "Find candidates for this job"
3. Matching Engine sourced 5-20 qualified candidates within 24 hours
4. Portal displays: "10 qualified candidates waiting (match score >75%)"
5. Employer clicks "View Candidates" → Sees resume + score + disability type
6. Can message candidates directly (d-tech messaging)
```

### Integration with Leistungsträger (Government Agencies)
```
Webhook to Bundesagentur für Arbeit (BA):
- When job posted with accessibility budget → Notify BA
- BA can automatically source candidates from their database
- Closes feedback loop: "Job posted → Candidates sourced → Hired → Outcome tracked"
```

---

## Deployment

### Development
- Local: Docker Compose (frontend, backend, PostgreSQL, Redis)
- Testing: Cypress (E2E), Jest (unit tests)

### Staging
- EKS cluster (1-3 worker nodes)
- PostgreSQL RDS (db.t3.small)
- Redis ElastiCache

### Production
- EKS cluster (5-10 worker nodes, auto-scaling)
- PostgreSQL RDS (db.r5.large, Multi-AZ)
- Redis ElastiCache (cluster mode)
- CloudFront CDN for static assets
- AWS Route 53 for DNS
- AWS Secrets Manager for credentials

### CI/CD
- GitHub Actions triggers on: push to main
- Build: npm install, npm run build
- Test: npm run test (jest + cypress)
- Deploy: kubectl apply (rolling update)
- Monitoring: CloudWatch metrics + alerts

---

## Security

- **OAuth 2.0 SSO** (Google, Microsoft, GitHub)
- **JWT tokens** (access + refresh)
- **HTTPS/TLS** (enforced)
- **Rate limiting:** 100 req/min per user
- **CORS:** d-tech frontend domain only
- **Input validation:** Zod (all endpoints)
- **SQL injection prevention:** Parameterized queries
- **CSRF protection:** SameSite cookies

---

## Monitoring & Performance

### Metrics
- API latency: P50 <100ms, P99 <500ms
- Error rate: <0.5%
- Uptime: 99.9%
- Job posting: <2 seconds to publish
- Candidate sourcing: <24 hours to 20 candidates

### Logging
- Request/response logging (ELK stack)
- Error tracking (Sentry)
- Performance monitoring (Datadog)

---

## Conclusion

The portal architecture is production-ready, scalable to 500+ employers, and deployed on AWS Frankfurt for GDPR compliance. Key differentiators: accommodation calculator, candidate sourcing integration, compliance automation, and ROI dashboard.

