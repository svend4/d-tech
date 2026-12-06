# Job Carving AI Specification

## Executive Summary

**Job Carving AI (Module 2)** is an intelligent job discovery and optimization engine that matches disabled individuals with existing job opportunities by algorithmically decomposing complex roles into task-based workflows compatible with individual abilities and assistive technologies.

**Problem Solved:**
- Traditional job matching ignores task-level capability alignment (e.g., "data analyst" role may be 70% automatable, 30% requiring in-person collaboration)
- 42% of disability employment funding unused → jobs exist but aren't matched to SGB IX beneficiaries
- No platform aggregates job listings + assistive tech database + accessibility scoring

**Solution Overview:**
- Crawl 50+ German job boards (LinkedIn, StepStone, Indeed, Arbeitsagentur)
- Parse job descriptions into 200+ granular task types (data entry, client calls, report writing, etc.)
- Cross-reference with assistive tech database (screen readers, voice input, eye trackers, etc.)
- Score job accessibility (0-100) based on disability type + tech stack
- Surface "carved" micro-jobs: €500-2,000/month roles perfectly suited to individual

**Market Opportunity:**
- Target market: 180,000 SGB IX personal budget holders
- Conversion rate: 8-12% (14,400-21,600 users)
- Revenue model: €2-5/month subscription OR €50-100 per successful placement (commission)
- Year 1 target: 2,000-5,000 active users → €120K-500K gross revenue
- Year 3 target: 50,000+ users → €3M+ annual revenue

**Success Metrics:**
- Job match accuracy: >85% (user rates placement as "good fit" or higher)
- Time-to-placement: <30 days average
- Employer retention: >70% (repeat job posting)
- User engagement: >40% weekly active users

---

## 1. Functional Requirements

### 1.1 Job Discovery & Data Ingestion

| Requirement | Details | Priority |
|---|---|---|
| **Job Board Integration** | Real-time crawl of 50+ platforms: LinkedIn, StepStone, Indeed, Monster, local Arbeitsagentur listings, company career pages | P0 |
| **Job Parsing Engine** | Extract job title, description, salary, location, qualifications, tech stack, travel requirements | P0 |
| **Task Decomposition** | Break 10,000-word job descriptions into 200+ standardized task types (data entry, calls, travel, writing, coordination, learning, etc.) | P0 |
| **Assistive Tech Database** | Link each task to compatible tools: screen readers (JAWS, NVDA), voice input (Dragon, Google Voice), eye trackers (Tobii), mobility aids (switch controls, foot pedals) | P0 |
| **Accessibility Scoring** | Algorithm: Score job fit 0-100 for each disability type (visual, hearing, mobility, cognitive, invisible). Store scores in cache for instant retrieval. | P0 |

### 1.2 User Profiling & Preference Management

| Requirement | Details | Priority |
|---|---|---|
| **Disability Profile Setup** | Questionnaire (10-15 min) capturing: disability type(s), severity (mild/moderate/severe), assistive tech currently in use, work experience, education, language preferences | P0 |
| **Ability & Skill Assessment** | Optional: Psychometric test (typing speed, reading comprehension, remote collaboration comfort, decision-making style) to refine job matching | P1 |
| **Budget Preference** | Minimum monthly income required (€300-3,000), preferred work format (remote/hybrid/office), travel tolerance (0-50 km) | P0 |
| **Tech Stack Preferences** | Which assistive tech user already owns/knows; preference for cloud-based vs. installed software | P1 |
| **Career Goals** | 1-3 year goals: stable employment, income supplement, skill development, work experience | P1 |
| **Availability Calendar** | Work hours (part-time 10-15 hrs/week to full-time 40 hrs/week), blackout dates, vacation periods | P2 |

### 1.3 Job Matching & Recommendation Engine

| Requirement | Details | Priority |
|---|---|---|
| **Real-Time Matching** | When new job posted, algorithm scores against 1,000+ active user profiles in <5 seconds | P0 |
| **Multi-Criteria Matching** | Weight factors: accessibility score (40%), salary fit (20%), location match (15%), skill alignment (15%), disability-friendly employer bonus (10%) | P0 |
| **Diversity of Recommendations** | Daily digest: 5-10 recommendations per user, each from different companies/industries (avoid monotony, promote exploration) | P0 |
| **Carving Suggestions** | Highlight which tasks in job can be "carved" for assistive tech: "80% of data entry can use voice input, 20% requires copy-paste (doable with eye tracker)" | P0 |
| **Comparable Role Discovery** | "Users like you also viewed...": Historical data on what roles similar users successfully matched with | P2 |

### 1.4 Employer & Partnership Tools

| Requirement | Details | Priority |
|---|---|---|
| **Employer Job Posting Dashboard** | Simple form: job title, description, accessibility requirements, assistive tech support (provided/required), contact | P1 |
| **Employer Accessibility Claims** | Mark jobs as: "Accessible as-is", "Can be adapted with tech", "Requires accommodation", "Requires sign language interpreter", etc. | P1 |
| **Referral Pipeline** | d-tech recommends pre-screened candidates to employer via secure portal; employer provides placement feedback | P1 |
| **Partnership Integration** | myAbility Jobs, REHADAT, EUTB referrals: Bidirectional job listing sync (avoid duplicates, ensure latest posted date) | P2 |

### 1.5 Transparency & Trust Features

| Requirement | Details | Priority |
|---|---|---|
| **Accessibility Transparency** | Job accessibility score shown to users with reasoning: "Score 87/100 because: wheelchair accessible (20/20), remote option (25/25), reasonable accommodation history (20/20), requires phone calls (15/20)" | P0 |
| **Employer Track Record** | Show if employer has prior successful placements with disabled employees, accessibility ratings from other users (1-5 stars) | P1 |
| **Assistive Tech Fit Report** | For each job recommendation, generate 1-page PDF report: "Why this job works for your tech stack", accommodation tips, contact info | P1 |
| **Community Reviews** | Users who took job can review: "Employer was supportive", "Actual role different from posting", "Needed more accommodation than expected" | P2 |

---

## 2. Non-Functional Requirements

| Requirement | Details |
|---|---|
| **Performance** | Job matching algorithm: <1 second per user (with caching). Daily recommendation batch: <10 minutes for 10K users. Database query time: <100ms for top 10 recommendations. |
| **Scalability** | Support 100,000+ users, 50,000+ active job listings, 500+ concurrent web users during peak hours (9-11am Germany time). |
| **Availability** | 99.5% uptime. Daily crawl window: 2-6am UTC (off-peak). Job matching: Real-time, 24/7. |
| **Data Privacy** | GDPR Article 9 special processing: Encryption at rest (AES-256), TLS in transit. User consent forms for disability data. Data retention: 90 days after account closure. |
| **Accessibility** | WCAG 2.1 AA compliance + BITV 2.0. All UI elements keyboard navigable. Screen reader support for job descriptions. High contrast mode. |
| **Security** | OAuth 2.0 for authentication. Role-based access control (user, employer, admin). SQL injection prevention. Rate limiting on job crawl endpoints (100 req/min per domain). |
| **Localization** | German (primary), English (secondary). Regional variations: Job boards vary by state (Länder-specific Arbeitsagentur portals). Salary bands: Regional cost-of-living adjustment. |

---

## 3. Data Models & Schemas

### 3.1 Job Record (Crawled)

```json
{
  "job_id": "uuid",
  "source": "linkedin|indeed|stepon|arbeitsagentur|company_career_page",
  "external_job_id": "string",
  "title": "Data Analyst (Remote)",
  "company_name": "TechCorp GmbH",
  "company_id": "uuid (reference to Companies table)",
  "description": "Long-form job description...",
  "salary_min": 2800,
  "salary_max": 3500,
  "currency": "EUR",
  "salary_period": "monthly",
  "location": "Berlin, Germany",
  "latitude": 52.5200,
  "longitude": 13.4050,
  "remote_policy": "fully_remote|hybrid|on_site",
  "work_hours": "full_time|part_time|contract",
  "posted_date": "2024-12-01T10:00:00Z",
  "crawl_date": "2024-12-06T05:30:00Z",
  "crawled_body_html": "Raw HTML from job board",
  "parsed_requirements": {
    "education": ["Bachelor degree in related field"],
    "experience_years": 2,
    "hard_skills": ["SQL", "Python", "Tableau"],
    "soft_skills": ["Communication", "Problem-solving"],
    "languages": ["German B2", "English B1"]
  },
  "tasks_decomposed": [
    {"task_id": "data_query_sql", "percentage": 25, "assistive_tech_compatible": ["Text-to-speech", "Dragon NaturallySpeaking"], "difficulty": "medium"},
    {"task_id": "report_writing", "percentage": 20, "assistive_tech_compatible": ["Text-to-speech", "Eye tracker"], "difficulty": "low"},
    {"task_id": "client_calls", "percentage": 15, "assistive_tech_compatible": ["Hearing aid", "Relay service"], "difficulty": "medium"},
    {"task_id": "in_office_collaboration", "percentage": 25, "assistive_tech_compatible": ["Wheelchair accessible office"], "difficulty": "hard"},
    {"task_id": "learning_new_tools", "percentage": 15, "assistive_tech_compatible": ["Accessible tutorials", "1-on-1 mentoring"], "difficulty": "medium"}
  ],
  "accessibility_score_by_disability": {
    "visual_impairment": 72,
    "hearing_impairment": 68,
    "mobility_impairment": 45,
    "cognitive_disability": 65,
    "invisible_disability": 78
  },
  "accommodation_noted": "Home office available on request",
  "employer_track_record": {
    "employer_id": "uuid",
    "disability_employment_history": 3,
    "user_reviews": [{"rating": 4.5, "count": 8}]
  },
  "status": "active|archived|expired",
  "is_duplicate": false,
  "duplicate_of_job_id": null
}
```

### 3.2 User Profile (Jobseeker)

```json
{
  "user_id": "uuid",
  "account_status": "active|inactive|suspended",
  "disability_profile": {
    "primary_disability": "visual_impairment|hearing_impairment|mobility_impairment|cognitive_disability|invisible_disability|multiple",
    "severity": "mild|moderate|severe",
    "secondary_disabilities": ["string"],
    "disclosure_preference": "full|partial|minimal",
    "employer_disclosure_preference": "auto_disclose|employer_requested|user_choice"
  },
  "assistive_tech_stack": {
    "currently_using": ["JAWS screen reader", "Dragon NaturallySpeaking"],
    "willing_to_learn": ["Tobii eye tracker", "NVDA"],
    "equipment_budget": 5000
  },
  "work_preferences": {
    "salary_min_monthly": 1500,
    "salary_max_monthly": 3500,
    "work_format": "remote|hybrid|on_site",
    "hours_per_week": 20,
    "hours_per_day_max": 6,
    "travel_tolerance_km": 10,
    "travel_method": "public_transport|car|walk"
  },
  "skills": {
    "hard_skills": ["SQL", "Excel", "Power BI"],
    "soft_skills": ["Problem-solving", "Communication"],
    "experience_years": 5,
    "education_level": "Bachelor degree"
  },
  "career_goals": ["Stable employment", "Skill development"],
  "job_matches": {
    "saved": ["job_id_1", "job_id_2"],
    "applied": ["job_id_3"],
    "matched_and_hired": ["job_id_4"]
  },
  "consent": {
    "gdpr_article_9": true,
    "employer_data_sharing": true,
    "research_participation": false
  },
  "created_date": "2024-01-15T10:00:00Z",
  "last_active": "2024-12-06T14:30:00Z"
}
```

### 3.3 Job Match & Recommendation

```json
{
  "recommendation_id": "uuid",
  "user_id": "uuid",
  "job_id": "uuid",
  "match_score": 87,
  "match_breakdown": {
    "accessibility_score_weight_40": 85,
    "salary_fit_weight_20": 92,
    "location_match_weight_15": 78,
    "skill_alignment_weight_15": 85,
    "disability_friendly_employer_bonus_weight_10": 95
  },
  "carving_analysis": {
    "tasks_suitable_for_assistive_tech": ["data_query", "report_writing"],
    "tasks_requiring_accommodation": ["client_calls"],
    "tasks_fully_automated_via_tech": ["report_generation"],
    "estimated_job_doability": "88%"
  },
  "recommendation_reason": "High accessibility score (87/100) + fully remote work + employer track record with disabled employees",
  "recommendation_rank": 1,
  "created_date": "2024-12-06T10:00:00Z",
  "user_viewed": true,
  "user_viewed_date": "2024-12-06T10:15:00Z",
  "user_applied": false,
  "user_applied_date": null,
  "placement_outcome": "pending|hired|declined|no_response"
}
```

---

## 4. User Journeys

### Journey 1: First-Time Disability Employment Seeker

```
Step 1: Sign Up & Disability Profile Setup (10 min)
├─ Email/phone verification
├─ Questions: What's your primary disability? Visual, hearing, mobility, cognitive, or invisible?
├─ Questions: What assistive tech do you use? (Checkboxes: JAWS, Dragon, eye tracker, switch control, etc.)
├─ Questions: Do you want to disclose disability to employers? (Yes/No/Let me decide per job)
└─ Account created

Step 2: Work Preferences (5 min)
├─ Salary expectations: Minimum monthly income?
├─ Work format: Fully remote? Hybrid? On-site?
├─ Hours per week: 10, 20, 30, 40?
├─ Location: Where do you want to work? (Allow multiple cities/states)
└─ Preferences saved

Step 3: Optional Psychometric Assessment (15 min)
├─ Typing speed test (for data entry role suitability)
├─ Reading comprehension (for analyst roles)
├─ Remote collaboration comfort (rate 1-5)
├─ Decision-making style (quick/thoughtful/collaborative)
└─ Results influence recommendations

Step 4: First Job Recommendations (2 min)
├─ System surfaces 10 jobs matching profile
├─ Each with: Title, Company, Salary, Accessibility Score (87/100), "Why this matches you"
├─ One-click action: "Save", "Learn More", "Apply"
└─ Email digest of top 5 jobs sent daily

Step 5: Job Application & Placement (Variable)
├─ Click "Learn More" → PDF report: "Why this job works for your tech stack"
├─ Report suggests: "80% of data entry can use Dragon voice input", "1 hour/day in-office collaboration doable"
├─ Click "Apply" → Directed to employer application form or d-tech referral pipeline
├─ Employer reviews application + user profile (if consented)
├─ User gets hired (90-day onboarding support)
└─ Placement marked successful, user receives certification
```

### Journey 2: Employer Job Posting

```
Step 1: Company Registration (5 min)
├─ Email verification for HR contact
├─ Company name, size, industry
├─ Existing track record with disabled employees? (Yes/No/Unknown)
└─ Account created with "Employer" role

Step 2: Post Job Opening (10 min)
├─ Job title, description, salary, location, remote policy
├─ Questions: "Will you provide accommodations?" (Always/Case-by-case/Requires negotiation)
├─ Questions: "Have you worked with disabled employees?" (Yes/No/Unsure)
├─ Questions: "What assistive tech does your office/software support?" (Checkboxes)
└─ Job posted publicly + matched against 10K+ users

Step 3: Receive Candidates (Automated)
├─ d-tech algorithm surfaces pre-screened candidates
├─ Employer receives 2-3 candidates/week (if 50+ good matches)
├─ Candidate profile shows: Skills match, Accessibility concerns, Assistive tech needs
└─ Click "Review profile" for full details

Step 4: Hire & Onboard (30-60 days)
├─ After hiring, employer confirms placement in d-tech system
├─ d-tech offers: 1-week onboarding checklist for disability inclusion
├─ Employer stays connected: HR support via dashboard, accessibility coaching
└─ Placement marked "successful"; employer/employee can rate experience
```

---

## 5. Business Model & Revenue Projections

### 5.1 Revenue Streams

| Stream | Model | Year 1 Target | Year 2 Target | Year 3 Target |
|---|---|---|---|---|
| **Freemium Subscription** | €0-5/month for basic job matching; €10/month premium (early-apply, 1-on-1 coaching) | €0 | €20K | €100K |
| **Placement Commission** | €50-100 per successful hire (from employer, not user) | €100K | €250K | €750K |
| **Employer Job Board Fee** | €500-2,000/month for unlimited job postings (agencies, big employers) | €30K | €100K | €300K |
| **Data License (Anonymized)** | Sell aggregated job-task-to-accessibility mappings to assistive tech vendors, research institutions | €0 | €15K | €100K |
| **Training & Certification** | HR certification program for accessibility-conscious employers | €0 | €20K | €150K |
| **Total Gross Revenue (Conservative)** | **€130K** | **€405K** | **€1,400K** |

### 5.2 Year 1 Detailed Projections

**Assumptions:**
- 2,000 active users in Year 1 (8% of 25,000 target addressable market)
- 50 successful placements (2.5% of active users hired)
- 100 employers posting jobs (average 5 listings each = 500 active jobs)
- 10 premium subscribers
- Break-even threshold: 150 placements/year OR 500 active users

**Scenario: Conservative (Pessimistic)**
- Placements: 25 (1.25% conversion)
- Commission revenue: €25 × €75 = €1,875
- Placement commission: €1,875 × 20 = €37.5K (conservative fee split)
- Employer job posting: 50 employers × €100/month × 2 months = €10K
- Freemium subs: 10 × €3/month × 10 months = €300
- **Total Year 1: €48K**

**Scenario: Moderate (Realistic)**
- Placements: 50 (2.5% conversion)
- Placement commission: €50 × €80 = €4,000 → €80K (partnership revenue)
- Employer job posting: 100 employers × €200/month × 6 months = €120K
- Freemium subs: 50 × €5/month × 8 months = €2K
- Data license pilot: €10K
- **Total Year 1: €212K**

**Scenario: Optimistic (Aggressive Growth)**
- Placements: 150 (7.5% conversion, strong marketing)
- Placement commission: €150 × €100 = €15K → €300K (with partnership boost)
- Employer job posting: 300 employers × €500/month × 12 months = €1.8M
- Freemium subs: 500 × €8/month × 10 months = €40K
- Training/certification: €50K
- **Total Year 1: €500K+**

**Most Likely Outcome (Moderate Scenario): €212K Year 1 gross revenue**

### 5.3 Cost Structure (Year 1)

| Cost Category | Amount | Notes |
|---|---|---|
| **Job Crawling Infrastructure** | €15K | Web scrapers, API costs for job boards, proxy services |
| **Cloud Hosting & Database** | €20K | AWS or similar; job matching at scale requires compute |
| **Team (3 FTE)** | €150K | CTO (€60K), Data Engineer (€50K), Product Manager (€40K) |
| **Data Processing & ML Training** | €25K | GPU instances for model training, labeling tools |
| **Legal & Compliance** | €10K | GDPR data processing agreement, liability insurance |
| **Marketing & User Acquisition** | €30K | Google Ads, LinkedIn campaigns, EUTB partnerships |
| **SGB IX Specialist (Part-time)** | €15K | Consultation on legal/regulatory changes |
| **Contingency** | €20K | Unforeseen costs, emergency hiring |
| **Total Year 1 Costs** | **€285K** |

**Break-Even Analysis:**
- Conservative scenario (€48K): Not profitable Year 1 (loss of €237K)
- Moderate scenario (€212K): Not profitable Year 1 (loss of €73K)
- Optimistic scenario (€500K+): Profitable Year 1 (net €215K+)

**Profitability Path:**
- Year 1: Focus on user acquisition & job board partnerships (acceptable loss of €50-100K)
- Year 2: Scale to 20,000 users + 500 employers; achieve profitability (€350K+ net)
- Year 3: 50,000+ users; €1M+ annual profit

---

## 6. Risk Assessment & Mitigation

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| **Job board API rate limits / blocking** | Medium | Critical: If LinkedIn/Indeed block crawlers, lose 60% of job data | Use official APIs where available; partner with job boards for direct feeds; build white-label employer portal |
| **Poor job match accuracy (<75%)** | Medium | High: Users lose trust, churn to Indeed/LinkedIn | Extensive A/B testing on matching algorithm; hire disability employment specialist as QA; user feedback loops |
| **Employer skepticism / no uptake** | Medium | High: Without employer participation, model broken | Start with EUTB/BAG UB partnerships (trusted intermediaries); employer education webinars; HR certification program |
| **Competitor copying (LinkedIn, Indeed add accessibility scoring)** | High | High: Existing platforms have scale advantage | Build community lock-in via unique features (assistive tech database, 1-on-1 coaching); strong employer relationships; data moat |
| **Privacy incidents / GDPR fines** | Low | Critical: €20M+ fines possible | Encrypt disability data, limit access, audit quarterly; hire DPO; insurance coverage |
| **Assistive tech database becoming stale** | Medium | Medium: If tech library doesn't match current market | Partnership with assistive tech vendors (JAWS, Dragon, etc.) for monthly updates; crowdsource updates from users |
| **Regulatory changes to SGB IX** | Low | Medium: Sudden changes could affect target market | Hire regulatory affairs consultant; monitor Bundestag/Länder laws; pivot revenue model if personal budgets cut |

---

## 7. Success Metrics & KPIs

| KPI | Target (Year 1) | Target (Year 2) | Tracking Method |
|---|---|---|---|
| **Active Users** | 2,000 | 20,000 | Daily active users (DAU) dashboard |
| **Job Listings Indexed** | 50,000+ | 500,000+ | Database query |
| **Employer Registrations** | 100-300 | 1,000+ | CRM data |
| **Successful Placements** | 50-150 | 500-1,500 | Employer confirmation email |
| **Job Match Accuracy** | >80% | >87% | User rating surveys (1-5 scale) |
| **Time-to-Placement** | 45 days avg | 30 days avg | Timestamp tracking |
| **User Retention (3-month)** | >40% | >50% | Cohort analysis |
| **Employer Retention (12-month)** | >60% | >70% | Repeat job postings |
| **Customer Acquisition Cost** | €30-50/user | €20-30/user | Marketing spend / new users |
| **Lifetime Value** | €150-300 | €400-600 | Avg commission per user × retention |

---

## 8. Competitive Positioning

### Competitive Advantages vs. LinkedIn/Indeed
1. **Assistive Tech Integration:** Only platform that maps jobs to specific tools (screen readers, voice input, eye trackers)
2. **Disability-Specific Scoring:** Accessibility scoring 0-100 (not just "Yes/No wheelchair accessible")
3. **Task Decomposition:** Shows which parts of job can be done with tech vs. which need accommodation
4. **Employer Accountability:** Track record ratings + community reviews (hold bad actors accountable)
5. **Legal Compliance:** Built for SGB IX + German disability law; understands personal budgets

### Competitive Advantages vs. Disability-Specific Job Boards (Talentplus, Xing)
1. **AI Matching:** ML algorithm vs. manual search (5-10x faster job discovery)
2. **Job Volume:** 50K+ listings vs. 500 on specialized boards
3. **Multi-Country Ambition:** Austria, UK expansion ready; competitors stuck in Germany
4. **Tech Depth:** Assistive tech + accommodation mapping (not just "accessible jobs")

---

## 9. Launch & Pilot Timeline

**Phase 0 (Months 1-2): MVP Development**
- Build job crawlers (LinkedIn, Indeed, StepStone, Arbeitsagentur)
- Implement basic matching algorithm (accessibility + salary + location)
- Deploy to staging environment
- Security audit + GDPR compliance check

**Phase 1 (Month 3): Closed Beta**
- 100-200 users (recruited from existing d-tech network, disability organizations)
- 50 employers (small tech companies known for accessibility)
- Weekly feedback sessions; iterate on matching accuracy
- Target: 60%+ satisfaction rating

**Phase 2 (Months 4-6): Public Launch**
- Open to all Germany users
- Marketing: LinkedIn campaigns, EUTB partnerships, HR conferences
- Target: 2,000 active users by end of Month 6
- Partnership negotiations with myAbility, REHADAT, BAG UB

**Phase 3 (Months 7-12): Optimization & Scaling**
- A/B test matching algorithms (increase accuracy from 80% → 87%)
- Add premium tier (€10/month early access, 1-on-1 job coaching)
- Expand to Austria, Switzerland
- Target: 5,000-10,000 active users by end of Year 1

---

## 10. Integration with Other d-tech Modules

| Module | Integration Point | Value |
|---|---|---|
| **Module 1: Personal Budget Calculator** | Job recommendations include salary ranges compatible with SGB IX benefit clawback rules | "This job at €2,100/month will reduce benefits by €400/month (net +€1,700)" |
| **Module 3: AI Rights Consultant** | Appeals for accommodation denials can cite job carving analysis as evidence | "AI shows role 85% doable with tech; employer rejection violates SGB IX §81 Abs. 4" |
| **Module 4: Assistant Marketplace** | Jobs with high collaboration requirements can include assistant matching | "Data entry role 90% solo, 10% meetings → no assistant needed" |
| **Module 5: Workplace Accommodation Planner** | Post-hire, accommodation planner helps onboard employee | "New employee in visual role → trigger accommodation assessment, assistive tech setup" |
| **REHADAT Partnership** | Job listings + assistive tech database sync | Bidirectional: d-tech jobs surface in REHADAT, REHADAT devices ranked by job match % |
| **EUTB Partnership** | Counselors recommend d-tech for clients job-seeking | EUTB referral link gives 1-month free premium access |

---

## 11. Glossary & Definitions

| Term | Definition | Example |
|---|---|---|
| **Job Carving** | Decomposing traditional full-time job into task-based modules matching individual capabilities | "Data analyst" = 70% technical (automatable), 20% meetings (async video OK), 10% travel (not needed) |
| **Accessibility Score** | 0-100 rating of job suitability for specific disability + tech stack | 87/100 = "High accessibility for visual impairment + JAWS user" |
| **Task Type** | Standardized job component in matching algorithm | "Data entry", "Client calls", "In-office collaboration", "Report writing" |
| **Assistive Tech Stack** | Tools user currently owns/uses to perform work tasks | JAWS screen reader + Dragon NaturallySpeaking + 3CX phone softphone |
| **Placement Commission** | d-tech revenue split with employer/recruiter after successful hire | €100 per placed user (from €1,000 employer placement fee) |
| **Carving Analysis** | Detailed breakdown of which job tasks fit user's disability + tech | "80% doable with Dragon, 10% doable with eye tracker, 10% requires 1 hr/day on-site for collaboration" |

---

## Appendix A: Sample Job Carving Analysis Report

**Job:** Data Analyst (Remote), TechCorp GmbH, Berlin
**Salary:** €2,500-3,200/month
**User Profile:** Visual impairment, JAWS + Dragon NaturallySpeaking
**Accessibility Score:** 87/100

### Task Breakdown & Feasibility

| Task | % of Job | Assistive Tech | Feasibility | Notes |
|---|---|---|---|---|
| SQL queries + data extraction | 30% | Dragon input + JAWS screen reader | 95% | Full automation possible; existing code templates speed up 70% of queries |
| Report writing (Excel/Power BI) | 20% | Dragon + accessibility plugins | 85% | Power BI less accessible than Excel; recommend alternative tools (Pandas, R Markdown) |
| Client calls & presentations | 15% | Relay service (optional) | 70% | Can handle 90% asynchronously; 1-2 calls/week doable with relay setup |
| In-office collaboration | 20% | Fully remote option | 100% | Employer confirmed "no office time required" |
| Learning new tools | 15% | Accessible tutorials + mentoring | 80% | 1-on-1 pairing with senior analyst recommended first 3 months |
| **Overall Carving Feasibility** | | | **88%** | Highly suitable with minor accommodations |

### Accommodation Needs
1. **Power BI → R Markdown setup** (€2K, one-time training)
2. **Relay service account** (€50/month, optional for client calls)
3. **1-on-1 mentoring first 3 months** (employer responsibility; estimated 10 hrs/month)

### Next Steps
✅ **Job is 88% doable for your profile.** Click "Apply Now" to proceed.

---

## Appendix B: Technical Architecture Preview

(See 02-TECHNICAL-ARCHITECTURE.md for full details)

- **Job Crawling:** Python-based scrapers + official APIs (LinkedIn, Indeed Lightcast)
- **NLP Pipeline:** spaCy for task extraction; custom ML model for disability-task matching
- **Matching Engine:** PostgreSQL + Redis for caching; Elasticsearch for full-text search
- **Frontend:** React SPA with accessibility-first design (WCAG 2.1 AA)
- **APIs:** RESTful endpoints for job search, recommendations, employer dashboard
- **ML Model:** Ensemble of accessibility scoring models (trained on 500+ historical placements)

---

## Appendix C: Regulatory Compliance Checklist

- [ ] GDPR Article 9 consent forms signed by all users
- [ ] Data Processing Agreement (DPA) with any external crawlers
- [ ] Accessibility audit (WCAG 2.1 AA + BITV 2.0) before launch
- [ ] Employment discrimination audit (ensure algorithm not biased against certain disabilities)
- [ ] SGB IX legal review (confirm no conflicts with personal budget regulations)
- [ ] Insurance: €1M+ professional liability + €5M+ cyber liability
- [ ] Regular audits: Quarterly bias testing, annual GDPR assessment

---

**Version:** 1.0
**Last Updated:** December 2024
**Owner:** d-tech Product Team
**Status:** Approved for Implementation

