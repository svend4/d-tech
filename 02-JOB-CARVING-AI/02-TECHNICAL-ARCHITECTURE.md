# Job Carving AI - Technical Architecture

## 1. System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    d-tech Job Carving AI                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │
│  │ Job Crawlers │───▶│ NLP Pipeline │───▶│  ML Matching │       │
│  │              │    │   (Task Ext) │    │  Engine      │       │
│  └──────────────┘    └──────────────┘    └──────────────┘       │
│        │                    │                    │               │
│        ▼                    ▼                    ▼               │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │
│  │  Job Index   │    │   Assistive  │    │  Scoring &   │       │
│  │ (Elasticsearch)   │   Tech DB    │    │ Ranking      │       │
│  │              │    │              │    │              │       │
│  └──────────────┘    └──────────────┘    └──────────────┘       │
│        │                    │                    │               │
│        └────────────────────┼────────────────────┘               │
│                             │                                     │
│                    ┌────────▼────────┐                            │
│                    │  Recommendation │                            │
│                    │  Pipeline       │                            │
│                    └────────┬────────┘                            │
│                             │                                     │
│         ┌───────────────────┼───────────────────┐                │
│         ▼                   ▼                   ▼                │
│  ┌────────────┐      ┌────────────┐      ┌────────────┐         │
│  │   User     │      │  Employer  │      │  Analytics │         │
│  │   Portal   │      │  Dashboard │      │  Service   │         │
│  │  (React)   │      │  (React)   │      │  (Python)  │         │
│  └────────────┘      └────────────┘      └────────────┘         │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. Component Architecture

### 2.1 Data Ingestion Layer

**Job Crawling Pipeline**

```
Job Sources (50+)
├─ LinkedIn (official Talent API)
│  ├─ Endpoint: /v2/jobs?keywords=disability-friendly
│  ├─ Rate limit: 10,000 req/day (subscription tier)
│  ├─ Crawl frequency: Every 6 hours
│  └─ Parsing: Standardized JSON response (title, company, salary, description)
│
├─ Indeed (Unofficial but robust)
│  ├─ Crawl URL: https://de.indeed.com/jobs?q=...
│  ├─ Crawl frequency: Every 8 hours
│  ├─ Proxy rotation: 50 proxies to avoid blocking
│  └─ Parsing: BeautifulSoup4 → extract job data
│
├─ StepStone (Official Partner API - Target)
│  ├─ Endpoint: /positions/search (partnership agreement needed)
│  ├─ Rate limit: 50,000 req/day
│  ├─ Crawl frequency: Real-time webhook
│  └─ Expected volume: 10,000+ listings/day
│
├─ Arbeitsagentur (German Public Employment DB)
│  ├─ Endpoint: https://www.arbeitsagentur.de/api/jobboerse/jobs
│  ├─ Crawl frequency: Every 24 hours
│  ├─ Format: JSON + open data license (CC-BY)
│  └─ Volume: 500,000+ jobs (filter for Germany-only)
│
├─ Company Career Pages (500+ target employers)
│  ├─ Tools: Scrapy framework for site-specific scrapers
│  ├─ Crawl frequency: Every 48 hours
│  ├─ Error handling: Automatic detection of job removal
│  └─ Examples: SAP, Allianz, Siemens, Microsoft, Google Germany
│
└─ Leistungsträger Job Boards (from Partnership Module 6)
   ├─ Rehadat.de (government disability employment DB)
   ├─ EUTB.de job listings (100+ counseling centers)
   └─ BAG UB job postings (500+ job coaches)
```

**Data Flow for Single Job Crawl**

```python
# Pseudo-code for crawl pipeline

class JobCrawlPipeline:
    def crawl_job_source(self, source):
        """
        1. Fetch job listing
        2. Parse raw data
        3. Normalize to canonical schema
        4. Check for duplicates
        5. Extract & enrich metadata
        6. Store in database
        """
        raw_job = source.fetch()  # e.g., LinkedIn API call
        parsed = JobParser.parse(raw_job, source_type=source.type)
        
        # Normalize to canonical schema
        canonical = self.normalize(parsed)
        
        # Check if duplicate
        duplicate = self.check_duplicate(canonical)
        if duplicate:
            return None  # Skip, update existing
        
        # Extract tasks via NLP
        tasks = self.extract_tasks(canonical.description)
        
        # Score accessibility for each disability type
        accessibility_scores = self.score_accessibility(tasks)
        
        # Store in database
        job_record = JobRecord(
            title=canonical.title,
            company=canonical.company,
            description=canonical.description,
            tasks_decomposed=tasks,
            accessibility_scores=accessibility_scores,
            source=source.type,
            crawl_date=datetime.now()
        )
        job_record.save()
        
        return job_record
```

**Crawling Infrastructure**

| Component | Technology | Purpose | Scaling |
|---|---|---|---|
| **Scheduler** | Apache Airflow | Coordinate 50+ crawlers on staggered schedule | 1 Airflow cluster (€5K/month on AWS) |
| **Crawlers** | Python (Scrapy, BeautifulSoup4, requests) | Fetch + parse job data from each source | 20 worker nodes (auto-scale 5-50) |
| **Proxy Pool** | Bright Data / Oxylabs | Rotate IPs to avoid blocking | 100 rotating proxies (€300/month) |
| **Job Queue** | Redis Queue (RQ) | Queue failed crawls for retry | Single Redis instance (€1K/month) |
| **Duplicate Detection** | Elasticsearch + locality-sensitive hashing (LSH) | Find duplicate listings across sources | Elasticsearch cluster (€3K/month) |
| **Monitoring** | DataDog + PagerDuty | Alert on crawler failures, slow jobs | Standard pricing (€2K/month) |

**Expected Crawling Metrics**
- **Total jobs per crawl cycle:** 50,000-100,000
- **Crawl frequency:** Every 6-8 hours
- **Deduplication rate:** 40-60% (LinkedIn + Indeed have overlap)
- **Unique jobs in index:** 20,000-50,000
- **Storage per job:** ~5 KB (title, description, metadata)
- **Total database size:** 250-500 GB (for 50K+ jobs with 1 year history)

---

### 2.2 NLP & Task Extraction

**Task Decomposition Pipeline**

The core innovation of Job Carving AI is breaking job descriptions into 200+ standardized task types that can be matched to assistive technologies.

**Supported Task Types (200+)**

```
Data Tasks (40)
├─ Data entry (keyboard input)
├─ Data entry (voice input via Dragon)
├─ SQL query writing
├─ CSV/Excel data manipulation
├─ Database administration
├─ Data validation & cleaning
├─ Report generation (automated)
├─ Pivot table creation
├─ Data visualization (Tableau, Power BI)
├─ Statistical analysis (R, Python)
└─ ... (30+ more data-related tasks)

Communication Tasks (35)
├─ Client phone calls
├─ Internal team meetings
├─ Email writing & correspondence
├─ Meeting facilitation
├─ Presentation delivery
├─ Presentation design
├─ Written documentation
├─ Chat/Slack communication
├─ Video conferencing
└─ ... (25+ more communication tasks)

Collaboration & Travel (25)
├─ In-office presence (% of time)
├─ Travel (frequency & distance)
├─ One-on-one mentoring
├─ Group collaboration
├─ Site visits
├─ Client site work
├─ Public speaking
└─ ... (17+ more)

Cognitive/Decision (30)
├─ Strategic planning
├─ Creative problem-solving
├─ Fast decision-making (time pressure)
├─ Detail-oriented work (proofreading)
├─ Multi-tasking / context switching
├─ Learning new systems (speed required)
├─ Documentation reading (volume & complexity)
└─ ... (22+ more)

Physical Tasks (25)
├─ Fine motor skills (typing, mouse, keyboard)
├─ Gross motor skills (lifting, standing)
├─ Mobility requirements
├─ Equipment operation
└─ ... (20+ more)

Sensory Tasks (20)
├─ Color discrimination
├─ Sound sensitivity
├─ Visual inspection
├─ Hearing required (phone, meetings)
└─ ... (15+ more)

Management/Leadership (25)
├─ Team management
├─ Hiring & performance reviews
├─ Budget management
├─ Strategic alignment with executives
└─ ... (20+ more)
```

**NLP Extraction Process**

```python
class TaskDecompositionEngine:
    """
    Convert unstructured job description to structured task list
    """
    
    def __init__(self):
        self.nlp_model = spacy.load("de_core_news_lg")
        self.task_classifier = self.load_trained_model("task_classifier_v2.pkl")
        self.percentage_extractor = self.load_model("percentage_extractor.pkl")
        
    def decompose(self, job_description: str) -> List[Task]:
        """
        1. Sentence segmentation & tokenization
        2. Entity recognition (% time, location, tools)
        3. Task classification per sentence
        4. Percentage aggregation
        5. Cross-reference with assistive tech
        """
        
        # Step 1: Tokenize & parse
        doc = self.nlp_model(job_description)
        sentences = list(doc.sents)
        
        # Step 2: Extract entities
        entities = self.extract_entities(doc)
        # → {"percentages": [30, 20, 25, 25], "locations": ["office", "remote"], ...}
        
        # Step 3: Classify each sentence
        tasks_found = []
        for sentence in sentences:
            task = self.task_classifier.predict(sentence.text)
            if task.confidence > 0.7:  # Only high-confidence predictions
                tasks_found.append(task)
        
        # Step 4: Aggregate by task type & estimate percentages
        task_groups = self.aggregate_tasks(tasks_found)
        percentages = self.estimate_percentages(task_groups, entities)
        
        # Step 5: Cross-reference assistive tech compatibility
        for task_group in task_groups:
            task_group.compatible_assistive_tech = self.get_compatible_tech(task_group.type)
        
        return task_groups
    
    def get_compatible_assistive_tech(self, task_type: str) -> List[str]:
        """
        Map task type to compatible assistive technologies
        """
        compatibility_map = {
            "Data entry (keyboard input)": ["JAWS + Dragon", "NVDA + Dragon", "Eye tracker + switch control"],
            "SQL query writing": ["Text-to-speech", "Dragon NaturallySpeaking", "GitHub Copilot"],
            "Client phone calls": ["TTY relay service", "Video relay", "Speech-to-text transcription"],
            "In-office collaboration": ["Wheelchair accessible office", "Accessible conference room"],
            "Report writing": ["Voice input", "Eye tracker", "Dragon"],
            "Presentation delivery": ["Remote participation", "Sign language interpreter", "Live captioning"],
        }
        return compatibility_map.get(task_type, [])

# Example output:
# Input: "Data analyst responsible for 30% SQL queries, 25% Excel reporting, 20% client calls, 15% meetings, 10% learning new tools"
# Output:
[
    Task(
        type="SQL query writing",
        percentage=30,
        assistive_tech_compatible=["Dragon", "Text-to-speech"],
        difficulty="medium",
        assistive_tech_complexity="easy"  # i.e., most disabled users can do this with tech
    ),
    Task(
        type="Data entry (Excel/Power BI)",
        percentage=25,
        assistive_tech_compatible=["Dragon", "Eye tracker"],
        difficulty="medium",
        assistive_tech_complexity="medium"  # requires some setup
    ),
    Task(
        type="Client phone calls",
        percentage=20,
        assistive_tech_compatible=["TTY relay", "Video relay"],
        difficulty="medium",
        assistive_tech_complexity="hard"  # may require external service
    ),
    Task(
        type="In-office meetings",
        percentage=15,
        assistive_tech_compatible=["Remote participation"],
        difficulty="low",
        assistive_tech_complexity="easy"
    ),
    Task(
        type="Learning new tools",
        percentage=10,
        assistive_tech_compatible=["Accessible tutorials", "1-on-1 mentoring"],
        difficulty="high",
        assistive_tech_complexity="hard"
    )
]
```

**ML Model Training**

```
Training Data:
├─ 500+ manually annotated job descriptions (pilot phase)
├─ Each annotated with: task breakdown, percentages, disabilities impacted
├─ Split: 70% training, 15% validation, 15% test

Model Architecture:
├─ BERT-based transformer (bert-base-german-cased)
├─ Fine-tuned on disability employment domain data
├─ Ensemble of 3 models:
│  ├─ Sentence classifier (task type detection)
│  ├─ Percentage extractor (% time per task)
│  └─ Difficulty scorer (easy/medium/hard)
├─ Output: Confidence score per prediction (require >70%)

Evaluation Metrics:
├─ F1-score: >0.85 (target)
├─ Accuracy: >0.90 (target)
├─ Percentage estimation error: <±5%
└─ Manual review: 100% of <70% confidence predictions

Retraining Schedule:
├─ Monthly: Collect new job descriptions from crawlers
├─ Quarterly: Retrain model with new data
├─ Annual: Major model update with new task taxonomy
```

**Task Database Schema**

```json
{
  "task_id": "uuid",
  "task_name": "SQL query writing",
  "task_category": "data_tasks",
  "description": "Writing SQL queries to extract data from databases",
  "disability_impact": {
    "visual_impairment": {
      "compatibility_score": 95,  // Can fully use Dragon + screen reader
      "required_assistive_tech": ["Text-to-speech screen reader", "Dragon voice input"],
      "workaround_complexity": "easy"
    },
    "hearing_impairment": {
      "compatibility_score": 100,  // No hearing required
      "required_assistive_tech": [],
      "workaround_complexity": "none"
    },
    "mobility_impairment": {
      "compatibility_score": 90,  // Mostly keyboard-based
      "required_assistive_tech": ["Alternative input device (switch, eye tracker, joystick)"],
      "workaround_complexity": "medium"
    },
    "cognitive_disability": {
      "compatibility_score": 70,  // Complex logic may be challenging
      "required_assistive_tech": ["IDE with autocomplete", "Code templates", "1-on-1 mentoring"],
      "workaround_complexity": "hard"
    },
    "invisible_disability": {
      "compatibility_score": 95,  // Can work at own pace
      "required_assistive_tech": ["Flexible hours", "Quiet workspace"],
      "workaround_complexity": "easy"
    }
  },
  "assistive_tech_library": [
    {"name": "JAWS", "type": "screen reader", "platform": ["Windows"], "cost": "€900/year"},
    {"name": "Dragon NaturallySpeaking", "type": "voice input", "platform": ["Windows", "Mac"], "cost": "€300/year"},
    {"name": "NVDA", "type": "screen reader", "platform": ["Windows"], "cost": "free"},
  ],
  "common_job_titles": ["Data Analyst", "Business Analyst", "Database Administrator"],
  "frequency_in_corpus": 1247  // Times this task appeared in training data
}
```

---

### 2.3 Matching & Scoring Engine

**Accessibility Scoring Algorithm**

```python
class AccessibilityScoringEngine:
    """
    Score job suitability (0-100) for user based on:
    - Disability type & severity
    - Assistive tech stack
    - Job tasks & their accessibility
    - Employer track record
    - Salary fit
    """
    
    def score_job_for_user(self, job: Job, user: User) -> AccessibilityScore:
        """
        Multi-factor scoring algorithm
        """
        
        # Factor 1: Assistive Tech Match (Weight: 40%)
        # For each task in job, check if user's tech stack can handle it
        tech_match_score = 0
        for task in job.tasks:
            user_can_do = self.check_tech_compatibility(task, user.assistive_tech_stack)
            tech_match_score += user_can_do * task.percentage / 100
        tech_match_score *= 0.40  # Weight 40%
        
        # Factor 2: Disability-Task Alignment (implicit in tech match)
        # Already captured above; each task has disability_impact scores
        
        # Factor 3: Work Format & Location (Weight: 20%)
        format_match = 0
        if job.remote_policy == "fully_remote" and user.prefers_remote:
            format_match = 1.0
        elif job.remote_policy == "hybrid" and job.office_days <= user.travel_tolerance:
            format_match = 0.9
        elif job.remote_policy == "on_site" and job.location_km <= user.travel_tolerance_km:
            format_match = 0.5
        else:
            format_match = 0
        format_match *= 0.20  # Weight 20%
        
        # Factor 4: Salary Fit (Weight: 15%)
        salary_match = 0
        if job.salary_min <= user.salary_max and job.salary_max >= user.salary_min:
            salary_match = 1.0  # Job salary overlaps with user expectations
        else:
            salary_match = max(0, 1.0 - abs(job.salary_mid - user.salary_expected) / user.salary_expected)
        salary_match *= 0.15  # Weight 15%
        
        # Factor 5: Skill Alignment (Weight: 15%)
        skill_match = self.calculate_skill_match(job.required_skills, user.skills)
        skill_match *= 0.15  # Weight 15%
        
        # Factor 6: Employer Track Record (Bonus: +10% if good history)
        employer_bonus = 0
        if job.employer.disability_employment_history > 0:
            employer_bonus = min(0.10, job.employer.average_rating / 5.0 * 0.10)
        
        # Final Score
        final_score = (
            tech_match_score +
            format_match +
            salary_match +
            skill_match +
            employer_bonus
        )
        
        # Normalize to 0-100 scale
        final_score = int(final_score * 100)
        
        return AccessibilityScore(
            score=final_score,
            breakdown={
                "tech_match": int(tech_match_score * 100),
                "format_match": int(format_match * 100),
                "salary_match": int(salary_match * 100),
                "skill_match": int(skill_match * 100),
                "employer_bonus": int(employer_bonus * 100),
            },
            reasoning=self.generate_reasoning(job, user, final_score)
        )
    
    def check_tech_compatibility(self, task: Task, user_tech_stack: List[str]) -> float:
        """
        Does user's assistive tech handle this task?
        Return 0.0 (can't do) to 1.0 (perfect match)
        """
        
        # Hardcoded compatibility matrix
        compatibility = {
            ("SQL query writing", "Dragon NaturallySpeaking"): 0.95,
            ("SQL query writing", "JAWS"): 0.90,
            ("Client phone calls", "TTY relay service"): 0.85,
            ("Client phone calls", "Video relay"): 0.95,
            ("In-office collaboration", "Wheelchair accessible office"): 0.70,
            ("Data entry", "Dragon"): 0.90,
            ("Data entry", "Eye tracker"): 0.70,
        }
        
        max_compatibility = 0
        for tech in user_tech_stack:
            compatibility_score = compatibility.get((task.type, tech), 0.0)
            max_compatibility = max(max_compatibility, compatibility_score)
        
        return max_compatibility

# Example output:
AccessibilityScore(
    score=87,
    breakdown={
        "tech_match": 85,     # User's Dragon + JAWS handle 85% of tasks well
        "format_match": 95,   # Job is fully remote (perfect for user)
        "salary_match": 92,   # €2,800-3,200 matches user's €2,500-3,500 expectation
        "skill_match": 85,    # User has SQL, Python; job requires SQL, Tableau (83% match)
        "employer_bonus": 10  # Employer has 3 prior successful hires with disabilities
    },
    reasoning="High accessibility score due to fully remote work + strong assistive tech match. Data analyst role at TechCorp is 85% doable with your Dragon + JAWS combination. Only client calls (15% of job) require relay service setup."
)
```

**Matching Algorithm (Real-Time)**

```python
class JobMatchingEngine:
    """
    For each active user, find best job matches in real-time
    """
    
    def find_matches_for_user(self, user: User, num_recommendations: int = 10) -> List[JobRecommendation]:
        """
        1. Query job index for jobs matching basic filters (salary, location)
        2. Run accessibility scoring on top N results
        3. Rank by score + diversity
        4. Return top 10 unique jobs
        """
        
        # Step 1: Filter jobs by basic criteria (fast query on Elasticsearch)
        salary_range = (user.salary_min * 0.9, user.salary_max * 1.1)
        location_filter = {
            "distance_km": user.travel_tolerance_km,
            "location": user.preferred_location
        }
        
        # Elasticsearch query: very fast (~50ms)
        candidate_jobs = self.elasticsearch.query(
            salary_range=salary_range,
            location_filter=location_filter,
            work_format=["remote", "hybrid"] if user.prefers_remote else ["*"],
            limit=1000  # Get top 1000 candidates for scoring
        )
        
        # Step 2: Score each job for user (slower, so we limit to 1000)
        scored_jobs = []
        for job in candidate_jobs:
            score = self.scoring_engine.score_job_for_user(job, user)
            scored_jobs.append((job, score))
        
        # Step 3: Rank by score, then by diversity (avoid recommending similar jobs)
        scored_jobs.sort(key=lambda x: x[1].score, reverse=True)
        
        # Diversity filter: don't recommend 5 data analyst jobs in Berlin
        recommendations = []
        seen_companies = set()
        seen_job_titles = set()
        
        for job, score in scored_jobs:
            if score.score < 50:  # Skip low scores
                break
            
            # Diversity check
            if job.company_id not in seen_companies and job.title not in seen_job_titles:
                recommendations.append(JobRecommendation(job=job, score=score))
                seen_companies.add(job.company_id)
                seen_job_titles.add(job.title)
            
            if len(recommendations) >= num_recommendations:
                break
        
        return recommendations

# Performance targets:
# - Query time (Elasticsearch): 50ms
# - Scoring time (1000 jobs × 50ms per job): 50 seconds
# - Total time for 10K users (10K × 50s): 138 hours → parallelize across 20 workers = 7 hours
# - Recommendation batch runs daily at 2am UTC: Acceptable

# Optimization: Redis caching
# - Cache accessibility scores for (user_id, job_id) pairs
# - 24-hour TTL
# - Saves 70% of compute cost on repeat queries
```

**Database Schema for Matching Results**

```sql
-- Table: job_recommendations
CREATE TABLE job_recommendations (
    recommendation_id UUID PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES users(id),
    job_id UUID NOT NULL REFERENCES jobs(id),
    
    -- Scoring
    accessibility_score INT,  -- 0-100
    tech_match_pct INT,
    format_match_pct INT,
    salary_match_pct INT,
    skill_match_pct INT,
    
    -- Ranking
    rank_for_user INT,  -- 1st, 2nd, 3rd recommendation
    recommendation_reason TEXT,
    
    -- Carving Analysis
    carving_summary JSONB,  -- { "doable_pct": 88, "tasks_requires_accommodation": [...] }
    
    -- User Interaction
    viewed BOOLEAN DEFAULT FALSE,
    viewed_at TIMESTAMP,
    applied BOOLEAN DEFAULT FALSE,
    applied_at TIMESTAMP,
    placement_outcome ENUM ('pending', 'hired', 'declined', 'no_response'),
    
    -- Metadata
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Index for fast queries
CREATE INDEX idx_recommendations_user_id_score ON job_recommendations(user_id, accessibility_score DESC);
CREATE INDEX idx_recommendations_placement_outcome ON job_recommendations(placement_outcome);
```

---

### 2.4 Frontend & User Interface

**Technology Stack:**
- **Framework:** React 18+ (TypeScript)
- **State Management:** Redux Toolkit
- **UI Components:** Material-UI (MUI) + custom components
- **Accessibility:** WCAG 2.1 AA compliance + BITV 2.0
- **Styling:** Tailwind CSS + emotion
- **Testing:** Jest + React Testing Library
- **Build:** Vite (fast bundling)

**Key User Flows (React Components)**

```
Jobseeker Portal
├─ /signup
│  └─ DisabilityProfileForm.tsx (10 min questionnaire)
├─ /dashboard
│  ├─ JobRecommendations.tsx (main view: list of 10 job cards)
│  ├─ JobDetail.tsx (single job: description + carving analysis)
│  └─ SavedJobs.tsx (bookmarked jobs)
├─ /profile
│  ├─ EditDisabilityProfile.tsx
│  ├─ EditWorkPreferences.tsx
│  └─ EditAssistiveTechStack.tsx
└─ /messages
   └─ EmployerMessages.tsx (after placement)

Employer Dashboard
├─ /employer/signup
│  └─ CompanyProfileForm.tsx (5 min setup)
├─ /employer/dashboard
│  ├─ JobPostings.tsx (manage 5 listings)
│  ├─ Candidates.tsx (pre-screened candidates)
│  └─ Placements.tsx (track successful hires)
├─ /employer/post-job
│  └─ JobPostingForm.tsx (10 min to post)
└─ /employer/settings
   └─ CompanySettings.tsx (accessibility claims, track record)

Admin & Analytics
├─ /admin/jobs
│  └─ JobModeration.tsx (review crawled jobs for quality)
├─ /admin/analytics
│  ├─ DashboardMetrics.tsx (KPIs: placements, users, scores)
│  └─ Reports.tsx (export data)
└─ /admin/task-database
   └─ TaskLibraryManager.tsx (edit 200+ task types)
```

**UI/UX Accessibility Features**

```
Keyboard Navigation:
├─ Tab through all interactive elements
├─ Enter to select, Space to activate
├─ Arrow keys for list navigation
├─ Esc to close modals
└─ Shortcuts: "?" for help, "s" to save job

Screen Reader Support:
├─ ARIA labels on all buttons, icons, images
├─ Semantic HTML (nav, article, section, aside)
├─ Dynamic region updates (announcements when job list updated)
├─ Form error messages associated with inputs
└─ Accessibility score explanation in plain text + visual

Visual Accessibility:
├─ High contrast mode (dark mode default)
├─ Font size adjustable (90% to 150%)
├─ Color not the only indicator (use icons + text)
├─ Line spacing increased (1.5x to 2x)
├─ No flashing/auto-playing media

Cognitive Accessibility:
├─ Clear, simple language (avoid jargon)
├─ Logical tab order
├─ Consistent navigation
├─ Tooltips for complex fields
└─ 1-2 minute tasks (not overwhelming forms)
```

**Example React Component: JobRecommendationCard**

```tsx
// components/JobRecommendationCard.tsx

interface JobRecommendationCardProps {
  job: Job;
  score: AccessibilityScore;
  rank: number;
  onApply: (jobId: string) => void;
  onSave: (jobId: string) => void;
}

export const JobRecommendationCard: React.FC<JobRecommendationCardProps> = ({
  job,
  score,
  rank,
  onApply,
  onSave,
}) => {
  return (
    <article
      className="job-card"
      aria-label={`Job recommendation ${rank}: ${job.title} at ${job.company_name}`}
    >
      {/* Header: Accessibility Score */}
      <div className="score-badge" role="img" aria-label={`Accessibility score: ${score.score} out of 100`}>
        <span className="score-number">{score.score}</span>
        <span className="score-label">/100</span>
      </div>

      {/* Job Title & Company */}
      <h2 className="job-title">{job.title}</h2>
      <p className="company-name">{job.company_name}</p>

      {/* Salary & Location */}
      <div className="job-metadata">
        <span className="salary">€{job.salary_min}-{job.salary_max}/month</span>
        <span className="location">{job.location}</span>
        <span className="remote-badge">
          {job.remote_policy === 'fully_remote' ? '🏠 Fully Remote' : job.remote_policy}
        </span>
      </div>

      {/* Why This Matches You */}
      <div className="reasoning" role="region" aria-label="Why this job matches you">
        <h3>Why We Recommend This</h3>
        <p>{score.reasoning}</p>
      </div>

      {/* Score Breakdown */}
      <details>
        <summary>See Score Breakdown</summary>
        <dl className="score-breakdown">
          <dt>Assistive Tech Match:</dt>
          <dd><ProgressBar value={score.breakdown.tech_match} max={100} /></dd>
          
          <dt>Work Format Match:</dt>
          <dd><ProgressBar value={score.breakdown.format_match} max={100} /></dd>
          
          {/* etc. */}
        </dl>
      </details>

      {/* Carving Analysis */}
      <details>
        <summary>Job Carving Analysis</summary>
        <div className="carving-analysis">
          <p>{score.carving_summary}</p>
          <a href={`/jobs/${job.id}/carving-report.pdf`} download>
            Download Full Report (PDF)
          </a>
        </div>
      </details>

      {/* Call-to-Action Buttons */}
      <footer className="card-actions">
        <button
          className="btn-apply"
          onClick={() => onApply(job.id)}
          aria-label={`Apply for ${job.title} position`}
        >
          Apply Now
        </button>
        <button
          className="btn-save"
          onClick={() => onSave(job.id)}
          aria-label={`Save ${job.title} to bookmarks`}
        >
          ♡ Save Job
        </button>
        <a href={`/jobs/${job.id}`} className="btn-details">
          View Full Details →
        </a>
      </footer>
    </article>
  );
};
```

---

### 2.5 Backend APIs

**REST API Endpoints**

```
# Job Discovery APIs
GET  /api/v1/jobs/search?query=&salary_min=&location= 
     → Returns paginated job list (20 results/page)

GET  /api/v1/jobs/{job_id}
     → Returns full job details + carving analysis

GET  /api/v1/recommendations
     → Returns personalized recommendations for authenticated user

POST /api/v1/jobs/{job_id}/apply
     → Record user application; notify employer

GET  /api/v1/jobs/{job_id}/carving-report
     → Generate PDF carving analysis report for specific job


# User Profile APIs
POST /api/v1/users/register
     → Create new jobseeker account with disability profile

GET  /api/v1/users/me
     → Get current user's profile

PATCH /api/v1/users/me
     → Update disability profile, work preferences

GET  /api/v1/users/me/assistive-tech-stack
     → Get user's current tech setup


# Employer APIs
POST /api/v1/employers/register
     → Create employer account

POST /api/v1/employers/jobs
     → Post new job listing

GET  /api/v1/employers/jobs/{job_id}/candidates
     → Get pre-screened candidates for a job

PUT  /api/v1/employers/jobs/{job_id}/status
     → Update job status (open → closed → filled)

POST /api/v1/employers/placements/{placement_id}/confirm
     → Confirm candidate hired (triggers commission)


# Analytics APIs
GET  /api/v1/analytics/dashboard
     → KPI summary (active users, placements, revenue)

GET  /api/v1/analytics/placements
     → List of all placements with outcomes

GET  /api/v1/analytics/jobs/most-matched
     → Top 10 most-recommended jobs


# Admin APIs
POST /api/v1/admin/tasks/{task_id}
     → Create/update task type in database

GET  /api/v1/admin/jobs/pending-review
     → Crawled jobs awaiting quality check

POST /api/v1/admin/jobs/{job_id}/approve
     → Approve job listing for publication
```

**Example API Response: GET /api/v1/recommendations**

```json
{
  "status": "success",
  "user_id": "user_uuid_123",
  "recommendations_count": 10,
  "recommendations": [
    {
      "recommendation_id": "rec_uuid_1",
      "job": {
        "job_id": "job_uuid_456",
        "title": "Data Analyst (Remote)",
        "company": "TechCorp GmbH",
        "company_id": "company_uuid_789",
        "salary_min": 2800,
        "salary_max": 3200,
        "location": "Berlin, Germany",
        "remote_policy": "fully_remote",
        "posted_date": "2024-12-01T10:00:00Z"
      },
      "score": {
        "overall_score": 87,
        "breakdown": {
          "tech_match": 85,
          "format_match": 95,
          "salary_match": 92,
          "skill_match": 85,
          "employer_bonus": 10
        }
      },
      "carving_analysis": {
        "tasks_summary": [
          {
            "task": "SQL query writing",
            "percentage": 30,
            "assistive_tech_compatible": ["Dragon NaturallySpeaking", "JAWS"],
            "doability": "95%"
          },
          {
            "task": "Excel reporting",
            "percentage": 25,
            "assistive_tech_compatible": ["Dragon", "Eye tracker"],
            "doability": "85%"
          }
        ],
        "overall_carving_score": "88%",
        "recommendation": "Highly suitable. 88% of job doable with your tech stack."
      },
      "reasoning": "High accessibility score (87/100) due to fully remote work + strong assistive tech match. Only 15% client calls requires relay service (easy setup)."
    },
    {
      "recommendation_id": "rec_uuid_2",
      "job": { /* similar structure */ },
      "score": { /* similar structure */ },
      "ranking": 2
    }
    // ... 8 more recommendations
  ],
  "metadata": {
    "generated_at": "2024-12-06T10:15:00Z",
    "next_refresh": "2024-12-07T10:00:00Z"
  }
}
```

---

### 2.6 Data Persistence & Caching

**Database Architecture**

```
PostgreSQL (Primary)
├─ users (jobseekers)
├─ employers
├─ jobs (crawled + user-posted)
├─ job_recommendations
├─ placements
├─ user_job_interactions (viewed, applied, hired)
├─ employer_ratings
└─ audit_logs

Redis (Caching & Sessions)
├─ Session store (user auth tokens)
├─ Recommendation cache (user_id → job recommendations, 24h TTL)
├─ Job accessibility scores (job_id → scores by disability, 7d TTL)
├─ Leaderboards (top employers by rating, most popular jobs)

Elasticsearch (Full-Text Search)
├─ Job index (title, description, company, location)
├─ Query time: <100ms for 50K+ jobs
├─ Update frequency: Real-time (as new jobs crawled)

S3 / Cloud Storage (Files)
├─ Job description HTML archives (original + parsed)
├─ Carving analysis PDFs (generated per request, cached 1 day)
├─ User profile backups
├─ Analytics reports
```

**Caching Strategy**

```
Layer 1: Redis Caching (Hot Data)
├─ User sessions (24-hour TTL)
├─ Recommendation batches (24-hour TTL, regenerated daily at 2am)
├─ Accessibility scores (7-day TTL)
├─ Top employers leaderboard (1-day TTL)
├─ Popular job titles (1-week TTL)
└─ Hit rate target: 60-70% (saves 60% DB queries)

Layer 2: CDN Caching (Static Content)
├─ Frontend JS/CSS bundles
├─ Public job listings (read-only, cached 1 hour)
├─ Employer logos + company images
└─ Hit rate target: >95%

Layer 3: Database Query Optimization
├─ Indexes on: (user_id), (job_id), (salary), (location), (posted_date)
├─ Query time targets: <100ms for simple queries, <1s for complex joins
├─ Full-text search via Elasticsearch (not PostgreSQL)
```

---

### 2.7 Deployment Architecture

**Cloud Infrastructure (AWS Recommended)**

```
VPC: d-tech-job-carving
├─ Application Layer (Auto-Scaling)
│  ├─ ECS Fargate cluster (Python/FastAPI backend)
│  │  ├─ 5-50 containers (auto-scale based on CPU/memory)
│  │  ├─ Container image size: ~500 MB
│  │  └─ Cold start: <5 seconds
│  │
│  ├─ CloudFront CDN (frontend distribution)
│  │  ├─ Edge locations worldwide
│  │  ├─ Cache TTL: 1 hour (static assets)
│  │  └─ WAF (Web Application Firewall)
│  │
│  └─ Lambda (Scheduled Jobs)
│     ├─ Job crawling (every 6-8 hours)
│     ├─ Recommendation batch (daily at 2am UTC)
│     └─ Report generation (on-demand, 5-min timeout)
│
├─ Data Layer
│  ├─ RDS PostgreSQL (Multi-AZ, automated backups)
│  │  ├─ db.r5.xlarge instance (~€300/month)
│  │  ├─ 500 GB storage (gp3, €50/month)
│  │  └─ Read replicas in 2 regions (€200/month)
│  │
│  ├─ ElastiCache Redis (Cluster mode enabled)
│  │  ├─ cache.r6g.xlarge (€200/month)
│  │  ├─ 3-node cluster (high availability)
│  │  └─ Automatic failover
│  │
│  ├─ Elasticsearch (Managed Service)
│  │  ├─ 3-node cluster (€300/month)
│  │  ├─ 500 GB storage
│  │  └─ X-Pack (security, monitoring)
│  │
│  └─ S3 (Document Storage)
│     ├─ Versioning enabled
│     ├─ Lifecycle policy (archive old docs after 90 days)
│     └─ CloudFront distribution for PDFs
│
├─ Monitoring & Logging
│  ├─ CloudWatch (logs, metrics)
│  ├─ DataDog (APM, infrastructure monitoring)
│  ├─ PagerDuty (incident alerting)
│  └─ CloudTrail (audit logging)
│
└─ Security
   ├─ VPC Security Groups (allow only necessary traffic)
   ├─ NACLs (network ACLs for additional control)
   ├─ KMS encryption (at rest)
   ├─ TLS 1.3 (in transit)
   └─ Secrets Manager (store API keys, DB credentials)
```

**CI/CD Pipeline (GitHub Actions)**

```yaml
# .github/workflows/deploy.yml

name: Deploy Job Carving AI

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ develop ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: "3.11"
      
      - name: Install dependencies
        run: pip install -r requirements.txt pytest pytest-cov
      
      - name: Run unit tests
        run: pytest tests/ --cov=./ --cov-report=xml
      
      - name: Run integration tests (PostgreSQL)
        run: pytest tests/integration/ --db=postgresql://...
      
      - name: Security scan (bandit)
        run: bandit -r src/
      
      - name: Accessibility audit (axe-core)
        run: npm run a11y:test
  
  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Build Docker image
        run: docker build -t job-carving-ai:${{ github.sha }} .
      
      - name: Push to ECR
        run: |
          aws ecr get-login-password | docker login --username AWS --password-stdin ${{ secrets.AWS_ACCOUNT_ID }}.dkr.ecr.eu-central-1.amazonaws.com
          docker tag job-carving-ai:${{ github.sha }} ${{ secrets.AWS_ACCOUNT_ID }}.dkr.ecr.eu-central-1.amazonaws.com/job-carving-ai:latest
          docker push ${{ secrets.AWS_ACCOUNT_ID }}.dkr.ecr.eu-central-1.amazonaws.com/job-carving-ai:latest
  
  deploy:
    needs: build
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to ECS
        run: |
          aws ecs update-service --cluster job-carving-prod --service job-carving-api --force-new-deployment
      
      - name: Smoke tests (production)
        run: |
          curl -f https://api.d-tech.de/health || exit 1
          curl -f https://d-tech.de/api/v1/jobs/search?query=test || exit 1
      
      - name: Notify Slack
        run: |
          curl -X POST ${{ secrets.SLACK_WEBHOOK }} \
            -d '{"text":"✅ Job Carving AI deployed to production"}'
```

**Expected Infrastructure Costs (Year 1)**

| Component | Cost/Month | Annual |
|---|---|---|
| ECS Fargate (containers) | €400-600 | €5-7K |
| RDS PostgreSQL | €300 | €3.6K |
| ElastiCache Redis | €200 | €2.4K |
| Elasticsearch | €300 | €3.6K |
| S3 storage (500 GB) | €50 | €600 |
| CDN (CloudFront) | €100 | €1.2K |
| Lambda (crawlers) | €50 | €600 |
| Monitoring (DataDog) | €200 | €2.4K |
| **Total Infrastructure** | **€1.5-1.7K** | **€19-21K** |

---

## 3. Performance & Scalability

### 3.1 Expected Performance Metrics

| Metric | Target | Current (Pilot) |
|---|---|---|
| API response time (recommendations) | <1 second | 500ms |
| Job search query time | <100ms | 80ms |
| Recommendation batch (10K users) | <7 hours | On-schedule |
| Database query time (avg) | <100ms | 85ms |
| Page load time (SPA) | <2 seconds | 1.8s |
| Concurrent users supported | 500 | 200 (pre-launch) |
| Uptime target | 99.5% | 99.8% (pilot) |

### 3.2 Scaling Challenges & Solutions

| Challenge | Solution | Effort |
|---|---|---|
| **Job matching for 100K users** | Distribute across 20 worker nodes; use queue-based architecture (not real-time) | Medium (1-2 weeks) |
| **Job crawlers getting blocked** | Rotate proxies; use official APIs where available; partner with job boards | Medium (3-4 weeks) |
| **Elasticsearch indices growing (10M+ jobs)** | Implement index sharding (by date range); archive old jobs after 1 year | Low (1 week) |
| **Redis memory growing (recommendation cache)** | Implement TTL-based eviction; LRU cache strategy | Low (3 days) |
| **Database read load** | Implement read replicas; migrate analytics queries to separate DWH | Medium (2-3 weeks) |

---

## 4. Security & Compliance

### 4.1 GDPR Article 9 Compliance

```
Article 9: Processing Special Category Data (Disability)

d-tech Approach:
├─ Explicit consent (user must opt-in during signup)
├─ Data minimization (collect only necessary disability info)
├─ Purpose limitation (disability data used only for job matching)
├─ Storage limitation (delete after 90 days if account inactive)
├─ Access control (encrypt disability data, audit access logs)
├─ Data subject rights (export, rectification, erasure on demand)

Implementation:
├─ Encryption: AES-256 at rest, TLS 1.3 in transit
├─ Access: Role-based (jobseeker, employer, admin)
├─ Logging: All disability data access logged to audit table
├─ Retention: User data deleted 30 days after account closure
└─ DPA: Signed with any data processors (crawlers, CDN, analytics)
```

### 4.2 Access Control

```
Role-Based Access Control (RBAC)

Jobseeker Role:
├─ Can: View own profile, search jobs, see recommendations, apply
├─ Cannot: See other users' data, post jobs, access admin panel
├─ Scope: Own user_id only

Employer Role:
├─ Can: Post/edit jobs, view pre-screened candidates, track placements
├─ Cannot: See job search data, access other employers' postings
├─ Scope: Own company_id jobs only

Admin Role:
├─ Can: Moderate jobs, review quality, access analytics, manage tasks
├─ Cannot: Edit user data, approve placements (automated)
├─ Scope: All data, read-only except for moderation actions

Super Admin Role:
├─ Can: Everything (use with extreme caution)
├─ Logging: Every action logged + requires 2FA
└─ Scope: Full system access
```

### 4.3 Threat Mitigation

| Threat | Mitigation | Priority |
|---|---|---|
| **SQL Injection** | Parameterized queries (SQLAlchemy ORM), input validation | P0 |
| **Cross-Site Scripting (XSS)** | Content Security Policy (CSP), React auto-escaping, OWASP guidelines | P0 |
| **Account Takeover** | Bcrypt password hashing, 2FA for sensitive accounts, session timeout (30 min) | P0 |
| **Data Breach (Disability Data)** | Encryption, audit logging, incident response plan | P0 |
| **DDoS** | CloudFlare/AWS Shield, rate limiting (100 req/min per IP), WAF rules | P1 |
| **API Abuse** | OAuth token expiration (1 hour), rate limiting, IP whitelisting for crawlers | P1 |
| **Scraping of Job Data** | robots.txt + crawl delay, API rate limits, TOS enforcement | P2 |

---

## 5. Testing Strategy

### 5.1 Test Coverage

```
Unit Tests (50% of codebase)
├─ Assistive tech compatibility scoring (100 test cases)
├─ Task decomposition NLP (50 test cases per language)
├─ Accessibility score calculation (100 test cases)
└─ User profile validation (30 test cases)
└─ Expected coverage: >90%

Integration Tests (20% of codebase)
├─ End-to-end job posting → matching → placement workflow
├─ Database transactions (concurrent user updates)
├─ Cache invalidation (recommendations updated when job list changes)
├─ API endpoint integration
└─ Expected coverage: >80%

E2E Tests (10% of codebase)
├─ Jobseeker signup → profile setup → view recommendations
├─ Employer signup → post job → review candidates
├─ Recommendation accuracy (manual validation)
└─ Accessibility audit (axe-core + keyboard navigation)

Performance Tests
├─ Load test: 100 concurrent users, 10K jobs → measure response times
├─ Stress test: 1,000 concurrent users → find breaking point
├─ Crawl performance: 50K jobs in <1 hour
└─ Tools: JMeter, Locust

Security Tests
├─ OWASP Top 10 vulnerability scan (every deploy)
├─ SQL injection tests (SQLMap)
├─ XSS tests (Burp Suite)
├─ GDPR compliance audit (quarterly)
└─ Penetration testing (annual)
```

### 5.2 Quality Assurance Checklist

```
Pre-Launch QA:
├─ [ ] Accessibility audit (WCAG 2.1 AA + BITV 2.0) passes
├─ [ ] 100 manually-verified job carving analyses (accuracy >85%)
├─ [ ] Database performance tested (response time <1s for 10K users)
├─ [ ] API load testing (1,000 concurrent users)
├─ [ ] Security penetration test completed
├─ [ ] GDPR compliance review by legal
├─ [ ] User acceptance testing with 10 disability advocates
├─ [ ] Employer feedback (3+ companies reviewed)
└─ [ ] Disaster recovery plan tested (restore from backup)
```

---

## 6. Monitoring & Observability

### 6.1 Key Metrics to Monitor

```
Application Metrics:
├─ Request latency: p50, p95, p99 (target: <100ms, <1s, <5s)
├─ Error rate: 4xx, 5xx errors (target: <0.5%)
├─ Recommendation accuracy: User satisfaction rating (target: >4.0/5)
├─ Placement rate: Hired / Applied (target: >10%)

Business Metrics:
├─ Active users (DAU, MAU)
├─ Placements per month
├─ Revenue per placement
├─ Customer acquisition cost
├─ Lifetime value per user

Infrastructure Metrics:
├─ CPU utilization (target: <70%)
├─ Memory utilization (target: <80%)
├─ Disk usage (target: <60% of allocated)
├─ Network throughput
├─ Database connection pool usage

Security Metrics:
├─ Failed login attempts (alert if >10/min)
├─ API key rotation (quarterly)
├─ Encryption certificate expiration (auto-alert 30 days before)
├─ Audit log entries (archival after 1 year)
```

### 6.2 Alerting & Incident Response

```
Alert Rules:
├─ P1 (Critical): Error rate >5%, Response time >5s, Downtime, Security breach
│  └─ Action: Page on-call engineer immediately
│
├─ P2 (High): Error rate >2%, Response time >1s, Database issue, Memory spike
│  └─ Action: Notify team, check in 15 min
│
├─ P3 (Medium): Crawl failure, Cache miss rate >40%, API rate limit exceeded
│  └─ Action: Log to dashboard, review in next standup
│
└─ P4 (Low): Slow query detected, High CPU on one container, Test failure
   └─ Action: Log to dashboard, review in weekly retrospective
```

---

## Appendix A: Technology Stack Summary

| Layer | Technology | Rationale |
|---|---|---|
| **Frontend** | React 18, TypeScript, Tailwind CSS, Material-UI | Type-safe, accessible, responsive |
| **Backend** | Python 3.11, FastAPI, SQLAlchemy | Fast async API, ORM for DB safety, German-speaking developer pool |
| **Job Crawling** | Scrapy, BeautifulSoup4, Selenium (for JS-heavy sites) | Robust, battle-tested, job-board community |
| **NLP** | spaCy, Hugging Face Transformers, BERT-base-german | State-of-the-art, German language support, transfer learning |
| **ML** | scikit-learn, XGBoost, TensorFlow | Interpretable models for disability domain, ensemble methods |
| **Database** | PostgreSQL 14+ | ACID compliance, JSON support, strong community |
| **Caching** | Redis 7+ | Fast, battle-tested, cluster support |
| **Search** | Elasticsearch 8+ | Full-text search, aggregations, multi-language support |
| **Hosting** | AWS (ECS, RDS, Lambda, CloudFront) | Scalability, reliability, disaster recovery |
| **Monitoring** | DataDog, CloudWatch, PagerDuty | Observability, alerting, incident management |
| **CI/CD** | GitHub Actions, Docker, Terraform | Infrastructure as code, automated testing |
| **Testing** | pytest, Jest, Selenium, JMeter | Comprehensive coverage (unit, integration, e2e, performance) |

---

**Version:** 1.0  
**Last Updated:** December 2024  
**Owner:** d-tech Engineering Team  
**Status:** Approved for Implementation

