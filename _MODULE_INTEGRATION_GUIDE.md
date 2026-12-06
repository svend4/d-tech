# d-tech: 5-Module Integration Architecture Guide

**Technical Documentation for d-tech Disability Employment Platform**

**Version 1.0** | Last Updated: December 2024

---

## Table of Contents

1. [Integration Architecture Overview](#integration-architecture-overview)
2. [Module-to-Module Integration](#module-to-module-integration)
3. [Data Model Integration](#data-model-integration)
4. [API Integration Specifications](#api-integration-specifications)
5. [Data Flow Examples](#data-flow-examples)
6. [Shared Infrastructure](#shared-infrastructure)
7. [Implementation Checklist](#implementation-checklist)
8. [Troubleshooting & Support](#troubleshooting--support)

---

## 🏛️ Integration Architecture Overview

### System Diagram (Text Description)

```
┌─────────────────────────────────────────────────────────────────────┐
│                        d-tech Ecosystem                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  User Dashboard / Employer Dashboard / Partner Dashboard            │
│         (React frontend, single login via OAuth 2.0)                 │
│                          |                                           │
├──────────────────────────┼──────────────────────────────────────────┤
│                          |                                           │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │          API Gateway (Express.js + Kong)                     │  │
│  │  Route requests to appropriate module + rate limiting        │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                          |                                           │
│        ┌─────────────────┼─────────────────┐                        │
│        |                 |                 |                        │
│   ┌────▼────┐    ┌────────▼────────┐  ┌────▼──────┐              │
│   │ Module 1 │    │   Module 2-5    │  │ Partners   │              │
│   │Personal  │◄──►│ Job Carving AI  │  │ Integration│              │
│   │Budget    │    │ AI Rights       │  │ Layer      │              │
│   │Calculator│    │ Marketplace     │  │            │              │
│   │          │    │ Accommodation   │  │ ├─ EUTB    │              │
│   │  Input:  │    │                 │  │ ├─ BAG-UB  │              │
│   │  User    │    │  Input: Job ID  │  │ ├─ REHADAT │              │
│   │  SGB IX  │    │        User ID  │  │ ├─ Assistants
│   │  Budget  │    │                 │  │ └─ Leistungsträger
│   │          │    │  Output:        │  │            │              │
│   │  Output: │    │  - Accommodations
│   │  €Budget │    │  - Cost Est.    │  │            │              │
│   │  Spent   │    │  - Assistant    │  │            │              │
│   │  Available
│   └────┬────┘    │    Recommendations    │            │              │
│        │         │  - Appeal Strategy    │            │              │
│        │         │  - ROI Calc           │            │              │
│        │         └────────┬──────────────┘ │            │              │
│        │                  │                 │            │              │
│        └──────────────────┼─────────────────┼────────────┘              │
│                           |                 |                        │
│  ┌────────────────────────▼─────────────────▼──────────────────┐  │
│  │      Shared Infrastructure Layer                             │  │
│  ├─────────────────────────────────────────────────────────────┤  │
│  │                                                               │  │
│  │  ┌─────────────────┐  ┌──────────────┐  ┌───────────────┐  │  │
│  │  │  PostgreSQL DB  │  │ Redis Cache  │  │ Event Bus     │  │  │
│  │  │  (Frankfurt)    │  │ (Real-time)  │  │ (Kafka/      │  │  │
│  │  │                 │  │              │  │  RabbitMQ)   │  │  │
│  │  │ ├─ Users        │  │ ├─ Budget    │  │ ├─ User      │  │  │
│  │  │ ├─ Jobs         │  │ ├─ Job      │  │ │  Created   │  │  │
│  │  │ ├─ Appeals      │  │ │  Matches  │  │ ├─ Job       │  │  │
│  │  │ ├─ Accommodations
│  │  │ ├─ Assistants   │  │ ├─ Appeals  │  │ │  Analyzed  │  │  │
│  │  │ ├─ Transactions │  │ │  Draft    │  │ ├─ Appeal    │  │  │
│  │  │ └─ Audit Log    │  │ └────────────┘  │ │  Submitted │  │  │
│  │  └─────────────────┘                    │ └─ Appeal    │  │  │
│  │                                         │  │  Outcome  │  │  │
│  │                                         │  └─ Payment  │  │  │
│  │                                         │  │  Processed│  │  │
│  │                                         │  └───────────┘  │  │
│  │  Encryption: AES-256 at rest, TLS 1.3 in transit          │  │
│  │  Backup: Daily snapshots to S3 (German region)             │  │
│  │  Monitoring: Prometheus + Grafana dashboards               │  │
│  └─────────────────────────────────────────────────────────────┘  │
│                           |                                        │
│        ┌──────────────────┼──────────────────┐                     │
│        |                  |                  |                     │
│   ┌────▼─────┐   ┌────────▼────────┐  ┌────▼──────┐              │
│   │ Stripe    │   │ REHADAT         │  │ Leistungsträger
│   │ Payment   │   │ Assistive Tech  │  │ Appeal APIs
│   │ Processing│   │ Database        │  │            │              │
│   └──────────┘   └─────────────────┘  └────────────┘              │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

### Architecture Principles

1. **Modular Design:** 5 independent modules sharing data via APIs
2. **Shared Infrastructure:** Single PostgreSQL + Redis + authentication layer
3. **Event-Driven:** Modules communicate via event bus for real-time coordination
4. **German Data Residency:** All data stored in AWS Frankfurt (GDPR compliance)
5. **Microservices Ready:** Each module can scale independently
6. **API-First:** REST + OAuth 2.0 for all integrations
7. **Accessibility Native:** WCAG 2.1 AA + BITV 2.0 by design, not retrofit

---

## 🔗 Module-to-Module Integration

### Module 1 (Personal Budget Calculator) → All Other Modules

**Purpose:** Personal Budget data drives cost estimation and feasibility analysis across all modules.

#### Data Shared
```json
{
  "user_id": "usr_12345",
  "total_budget": 1200,  // € per month
  "spent_ytd": 4500,     // € total year-to-date
  "available": 7500,     // € remaining in current year
  "monthly_reset": true, // Resets on specific date per Länder
  "leistungstraeger": "LAGeSo Berlin",
  "laender": "Berlin",
  "disability_profile": ["mobility", "communication"],
  "budget_reset_date": "2024-01-01"
}
```

#### API Endpoint
```
GET /api/v1/personal-budget/{user_id}
Authorization: Bearer {access_token}
Response: { amount, spent_ytd, available, monthly_reset, Leistungsträger, Länder }
Status codes: 200 (success), 401 (unauthorized), 404 (user not found)
```

#### Integration with Module 2 (Job Carving AI)
- **Use case:** When analyzing a job, check if accommodation cost fits within personal budget
- **Flow:**
  1. User submits job for analysis
  2. Module 2 calls Module 1 API: `GET /personal-budget/{user_id}`
  3. Module 2 receives €1,200/month available
  4. Module 2 analyzes job → requires €300/month accommodation (accessible workstation)
  5. Module 2 determines: €300 / €1,200 = 25% budget utilization (feasible)
  6. Module 2 returns: "Job is budget-feasible" + cost breakdown

**Example:**
```
Maria (Berlin, €800/month budget) seeks IT support role
→ Module 2 identifies: accessibility parking (€50), communication coach (€400), tech tools (€100)
→ Total: €550/month
→ Available: €800 - €300 YTD = €500
→ ALERT: Budget insufficient → Recommend Module 3 (Appeal for more funding) + Module 5 (Employer co-funding)
```

#### Integration with Module 3 (AI Rights Consultant)
- **Use case:** When appealing benefits, understand current budget utilization and gaps
- **Flow:**
  1. User wants to appeal accommodation decision
  2. Module 3 calls Module 1 API: `GET /personal-budget/{user_id}`
  3. Module 3 learns: €800/month total, €400 spent on current accommodations, €400 available
  4. Module 3 appeals for €500/month additional (cost of recommended assistive tech)
  5. Appeal strengthened: "User currently uses €400/month accommodations; additional €500 reasonable"

**Example:**
```
Klaus (Bavaria, €1,500/month) appealing wheelchair accessibility funding
→ Module 1 shows: €600 spent on existing accommodations, €900 available
→ Module 3 calculates: Appeal for €400/month accessibility parking + ramp maintenance
→ Strengthens case: "Existing accommodation spending (€600) + new request (€400) = €1,000/month (67% utilization, reasonable"
```

#### Integration with Module 4 (Assistant Marketplace)
- **Use case:** When matching assistants, estimate feasible hourly rates based on available budget
- **Flow:**
  1. User wants to hire job coaching assistant
  2. Module 4 calls Module 1 API: `GET /personal-budget/{user_id}`
  3. Module 4 learns: €1,200 available, but €300 already allocated to accommodations
  4. Module 4 calculates: €900 available for assistant → €22.50/hour (40 hours/month)
  5. Module 4 filters: Show only assistants charging ≤€22.50/hour

**Example:**
```
Petra (Hamburg, €1,400/month) seeking job coaching
→ Module 1: €1,400 available, €200 spent on hearing loop tech, €1,200 remaining
→ Module 4: Recommends coaches at €20-25/hour (50 hours/month = €1,000-1,250)
→ Marketplace: Shows 15 coaches within budget
```

#### Integration with Module 5 (Accommodation Planner)
- **Use case:** When estimating employer accommodation costs, determine personal budget contribution
- **Flow:**
  1. Employer analyzes accessibility for Klaus (wheelchair user)
  2. Module 5 identifies: €300 cost for accessibility ramp + €150 reserved parking
  3. Module 5 calls Module 1 API: `GET /personal-budget/{user_id}`
  4. Module 5 learns: Klaus has €250/month available for accommodation
  5. Module 5 recommends: Klaus covers €250 from personal budget, employer covers €200
  6. Increases employer ROI: "Cost-shared accommodation = lower employer cost + higher employee buy-in"

**Example:**
```
Employer (AccessTech GmbH) installing standing desk for Alexander (Munich)
→ Module 5: Identify cost: €400 initial + €20/month maintenance
→ Module 1: Alexander has €150/month available
→ Recommendation: Alexander covers €150, company covers €50 + maintenance
→ Result: Shared investment model increases retention 20%
```

---

### Module 2 (Job Carving AI) ↔ Module 4 (Assistant Marketplace)

**Purpose:** Job analysis identifies assistant needs; Marketplace matches qualified assistants.

#### Data Shared
```json
// Module 2 → Module 4: Job Analysis Results
{
  "job_id": "job_567",
  "job_title": "IT Support Specialist",
  "accessibility_requirements": [
    { "barrier": "phone_communication", "accommodation": "TTY device" },
    { "barrier": "mobility_access", "accommodation": "Accessible parking" },
    { "barrier": "cognitive_load", "accommodation": "Job coach - independence training" }
  ],
  "assistant_skills_required": ["independence_training", "communication_support"],
  "job_location": "Berlin",
  "job_salary": 1800,
  "placement_success_probability": 0.75
}
```

#### API Endpoints

**Module 2 → Module 4: Predict assistant needs**
```
POST /api/v1/job-analysis/predict-assistant-needs
{
  "job_id": "job_567",
  "job_description": "IT support role requiring...",
  "accessibility_barriers": ["mobility", "communication"]
}
Response: {
  "assistant_specialization_needed": ["communication_support", "independence_training"],
  "estimated_hours_per_week": 10,
  "estimated_cost_per_month": 400,
  "placement_difficulty": "moderate"
}
```

**Module 4 → Module 2: Assistant capability feedback**
```
GET /api/v1/assistants/capability-score
{
  "job_id": "job_567",
  "required_specializations": ["communication_support", "independence_training"],
  "location": "Berlin"
}
Response: {
  "assistants_available": 23,
  "average_capability_score": 0.82,
  "placement_confidence": 0.85,
  "avg_cost": 385
}
```

#### Integration Flow (Real-time)
1. User submits IT support job (Berlin, deaf candidate)
2. Module 2 analyzes job description → identifies barriers: hearing, communication, navigation
3. Module 2 triggers webhook: `POST /api/v1/assistants/job-match-request`
   ```
   {
     "job_id": "job_567",
     "user_id": "usr_234",
     "specializations_needed": ["communication_support", "deaf_support"],
     "hours_available_per_week": 15,
     "max_budget": 400
   }
   ```
4. Module 4 receives webhook → searches marketplace
   - Filters assistants by specialization (deaf support, communication)
   - Checks availability (Berlin area)
   - Verifies pricing (≤€400/month)
5. Module 4 returns: 8 matched assistants, ranked by experience
6. Module 2 integrates results into job recommendation
7. User sees: "Job is feasible with matched assistant: 'Sarah—Deaf Support Specialist, 12 years experience, €18/hour'"

#### Example Scenario
```
Marcus (Hamburg, deaf, unemployed) is analyzing Berlin Warehouse Supervisor role
→ Module 2: Analyzes role → Identifies barriers: verbal communication, emergency alerts, team coordination
→ Module 2: "This role requires communication support assistant"
→ Module 2: Calls Module 4 → "Show me communication support specialists in Hamburg"
→ Module 4: Returns 12 specialists within budget
→ Module 2: "Marcus, this role is feasible with communication coach. We've matched 12 coaches from €15-22/hour"
→ Marcus clicks: "Browse available coaches" → Module 4 marketplace
→ Marcus selects: "Robert - 15 years experience, €20/hour, 4.9 stars"
→ Module 2: "Great! Robert is available. Let's schedule a job coaching session for next Tuesday"
→ Outcome: 2-week placement cycle (vs 8-week traditional)
```

---

### Module 2 (Job Carving AI) → Module 5 (Accommodation Planner)

**Purpose:** Job analysis triggers employer accessibility assessment and accommodation planning.

#### Data Shared
```json
// Module 2 → Module 5: Automated Accommodation Trigger
{
  "job_id": "job_890",
  "employer_id": "emp_456",
  "job_title": "Warehouse Supervisor",
  "user_disability_profile": ["mobility", "chronic_pain"],
  "identified_barriers": [
    { "barrier": "standing_requirement", "severity": "high" },
    { "barrier": "heavy_lifting", "severity": "medium" },
    { "barrier": "noise_level", "severity": "low" }
  ],
  "recommended_accommodations": [
    "standing desk alternative (sit-stand or stool)",
    "lightweight tool assistance",
    "hearing protection + communication system"
  ],
  "estimated_cost": 450
}
```

#### API Endpoint
```
POST /api/v1/accommodation-assessment/auto-trigger
{
  "job_id": "job_890",
  "employer_id": "emp_456",
  "user_id": "usr_567",
  "identified_barriers": ["standing_requirement", "heavy_lifting"]
}
Response: {
  "assessment_id": "assess_001",
  "status": "in_progress",
  "employer_notification_sent": true,
  "estimated_completion": "2024-12-15"
}
```

#### Integration Flow (Webhook-Driven)
1. User (Klaus, wheelchair) applies for Warehouse Supervisor role at AccessTech GmbH
2. Module 2 analyzes job → identifies: standing requirement, mobility access, communication
3. Module 2 triggers webhook: `POST /api/v1/accommodations/trigger-assessment`
4. Module 5 receives webhook → auto-creates assessment:
   - Employer: AccessTech GmbH
   - Job: Warehouse Supervisor
   - User disability: Mobility (wheelchair)
   - Barriers: Standing, stairs, narrow aisles
5. Module 5 generates employer-facing report:
   - **Recommended accommodations:**
     1. Accessible parking (€50/month)
     2. Ramp to warehouse entrance (€200 one-time)
     3. Sit-stand desk for supervisory station (€300)
     4. Wide aisles for wheelchair movement (structural, €5,000 capital)
   - **Estimated ROI:** Klaus is experienced supervisor → €12K/month productivity benefit → 2-month payback
6. Module 2 dashboard shows to Klaus: "Job recommendation in progress—accessibility team reviewing employer feasibility"
7. Employer receives notification: "Accessibility assessment ready for Warehouse Supervisor role—review recommendations & start planning"

#### Example Scenario
```
Petra (Munich, deaf) seeking Customer Service Manager role at TechCorp
→ Module 2: Job analysis → identifies: phone-based role, team meetings, hearing bells
→ Module 2: Triggers accommodation assessment (Petra is deaf, role is hearing-focused)
→ Module 5: Auto-generates accessibility plan for TechCorp:
   - Video relay for phone calls (€50/month)
   - Live captions for meetings (€100/month software)
   - Visual alert system (€300 setup)
   - Communication board for quick references (€100)
   - Total: €250/month + €400 setup
→ Module 5: ROI calculation: Petra's customer satisfaction = €18K/month value → 1.5-week payback
→ TechCorp: "Accessibility ROI is excellent. Let's hire her."
→ Outcome: Petra employed in 3 weeks (vs 12+ week traditional hiring)
```

---

### Module 3 (AI Rights Consultant) → Leistungsträger Partners

**Purpose:** Appeal outcomes feed back into benefit system; successful appeals inform policy decisions.

#### Data Shared
```json
// Module 3 → Leistungsträger: Appeal Submission
{
  "appeal_id": "appeal_234",
  "user_id": "usr_890",
  "original_decision": "REJECTED - Accommodation funding insufficient justification",
  "appeal_strategy": "Cost-benefit analysis demonstrates employer co-funding feasible",
  "supporting_case_law": [
    {
      "case_id": "BSG_2023_B4_11",
      "relevance": "Similar mobility accommodation appeal—success rate 78%",
      "precedent": "Employer co-funding constitutes reasonable accommodation"
    }
  ],
  "generated_documents": [
    {
      "doc_type": "APPEAL_LETTER",
      "language": "German",
      "content_summary": "Appeal emphasizes employer co-funding model + case law precedents"
    }
  ],
  "leistungstraeger": "LAGeSo Berlin",
  "submitted_timestamp": "2024-12-01T10:30:00Z"
}
```

#### API Endpoint
```
POST /api/v1/leistungstraeger/appeal-submission
Authorization: Bearer {leistungstraeger_oauth_token}
{
  "appeal_id": "appeal_234",
  "user_id": "usr_890",
  "case_law_precedents": [...],
  "strategy_summary": "Cost-benefit + employer co-funding",
  "document_urls": ["https://api.d-tech.de/documents/appeal_letter_234.pdf"]
}
Response: {
  "submission_id": "sub_001",
  "receipt_timestamp": "2024-12-01T10:35:00Z",
  "expected_decision_date": "2025-02-01",
  "case_tracking_url": "https://lagen.berlin.de/cases/sub_001"
}
```

#### Integration Flow (Multi-Step)
1. User (Marcus, Berlin) appeals rejected accommodation decision to LAGeSo
2. Module 3 analyzes case:
   - Original decision: "€400/month personal assistant not justified—too expensive"
   - Marcus's arguments: "Assistant enabling €18K/month productivity as warehouse foreman"
   - Case law search: Finds 50 similar cases, 72% success rate with cost-benefit argument
   - Generated document: 8-page appeal letter with precedent citations, cost analysis, employer support letter
3. Module 3 submits via LAGeSo API: `POST /leistungstraeger/appeal-submission`
4. LAGeSo receives submission + AI-generated documents
5. LAGeSo case officer reviews:
   - Standard review: 6-8 weeks
   - d-tech submission: Pre-formatted, case law included, cost-benefit clear
   - Review time reduced to: 3-4 weeks (40% faster)
6. LAGeSo decision: APPROVED (AI Rights recommendation was accurate)
7. Module 3 receives webhook: `POST /api/v1/appeals/outcome-notification`
   ```
   {
     "appeal_id": "appeal_234",
     "outcome": "APPROVED",
     "decision_date": "2024-12-15",
     "approved_amount": 400,
     "appeal_success_rate_this_case": 1.0
   }
   ```
8. Module 3 updates user: "Congratulations! Your appeal was approved. €400/month personal assistant funding approved."
9. Module 1 updates budget: User's budget increases by €400/month
10. Module 4 triggered: "Assistant marketplace funding confirmed—you can now hire assistant"

#### Feedback Loop (Policy Improvement)
- Module 3 collects outcome data: appeal_id, success/failure, Leistungsträger, decision_date, accommodation_type
- Monthly aggregation: "52 appeals submitted in December 2024, 72% success rate"
- Leistungsträger insight: "Appeals with cost-benefit analysis have 85% success vs 60% without"
- Policy implication: Leistungsträger updates guidance to expect cost-benefit analysis (improves upstream decisions)

#### Example Scenario
```
Petra (deaf, Munich) appeals rejected funding for video relay service
→ Original decision (October): "Video relay is luxury, not essential accommodation"
→ Module 3: Analyzes case → finds 12 successful precedents where video relay approved
→ Module 3: Generates appeal with:
   - Cost analysis: €100/month video relay enables €20K/month customer service salary
   - Case law: 3 similar Munich cases where video relay approved by Bayerisches Landesamt
   - Employer letter: "We support video relay—Petra is our top performer"
→ Module 3: Submits via Munich Leistungsträger API
→ Leistungsträger: Reviews in 4 weeks (vs typical 8 weeks)
→ Decision (December): APPROVED - "Video relay is essential for hearing-dependent role"
→ Module 1: Updates Petra's budget +€100/month
→ Module 4: "Petra, your video relay is now funded. You can proceed with job search"
→ Petra: Employed in IT company within 3 weeks
→ Outcome: Appeal + employment success; Leistungsträger data improves future decisions
```

---

### Module 4 (Assistant Marketplace) ↔ Module 5 (Accommodation Planner)

**Purpose:** Assistant qualifications inform accommodation recommendations; accommodations identify assistant skill gaps.

#### Data Shared
```json
// Module 4 → Module 5: Assistant Capability Profile
{
  "assistant_id": "ast_123",
  "specializations": [
    "job_coaching",
    "independence_training",
    "communication_support"
  ],
  "certifications": [
    { "name": "German Job Coach Certification", "issuer": "BAG-UB" },
    { "name": "Deaf Support Specialist", "issuer": "DBSV" }
  ],
  "experience_years": 8,
  "language_skills": ["German", "English", "German Sign Language"],
  "geographic_coverage": ["Berlin", "Brandenburg"]
}
```

#### API Endpoint
```
GET /api/v1/assistants/{assistant_id}/capabilities
Response: {
  "specializations": [...],
  "certifications": [...],
  "language_skills": [...],
  "max_hours_per_month": 160,
  "hourly_rate": 22,
  "experience_years": 8,
  "geographic_coverage": ["Berlin", "Brandenburg"]
}
```

#### Integration Flow (Real-Time Matching)
1. Employer (AccessTech) uses Module 5 to assess accessibility needs for new IT Support role
2. Module 5 identifies accommodations needed: "Job coaching for independence training, communication support"
3. Module 5 calls Module 4 API: `GET /assistants/match?specialization=independence_training&location=Berlin`
4. Module 4 returns: 15 assistants with independence training certification in Berlin
5. Module 5 ranks assistants by:
   - Relevant certifications (BAG-UB Job Coach cert = highest score)
   - Experience years (8+ years = higher priority)
   - Availability (can accommodate job placement timeline)
   - Cost (within employer budget)
6. Module 5 displays to employer: "Recommended assistants for this role"
7. Employer clicks: "Hire Assistant" → Redirects to Module 4 marketplace for contract negotiation

#### Reverse Flow (Accommodation → Assistant)
1. Module 5 identifies need: "Role requires wheelchair accessibility + mobility coaching"
2. Module 5 calls Module 4 API: `GET /assistants/match?specialization=mobility_coaching`
3. Module 4 returns: 8 mobility coaching assistants in area
4. Module 4 also returns: "Assistant #3 (Robert) has wheelchair accessibility experience + relevant certification"
5. Module 5 recommends to employer: "Robert combines mobility coaching + accessibility expertise—highest fit"

#### Example Scenario
```
Klaus (wheelchair user) placed in Warehouse Supervisor role with Module 2
→ Module 5: Employer now needs to plan accommodations
→ Module 5: Identifies needs:
   - Accessibility parking (€50/month)
   - Ramp construction (€200)
   - Mobility coaching for new role navigation (10 hours/month)
→ Module 5: Calls Module 4 → "Show me mobility coaching specialists with warehouse experience in Munich"
→ Module 4: Returns 3 assistants:
   1. Robert - 12 years warehouse experience, €22/hour, 4.9 stars
   2. Sarah - 8 years warehouse + accessibility, €20/hour, 4.8 stars
   3. Michael - 5 years general mobility coaching, €18/hour, 4.5 stars
→ Module 5: Recommends Robert (most warehouse experience)
→ Employer: "Let's hire Robert for Klaus's onboarding"
→ Module 4: Contracts Robert at €22/hour × 10 hours/month = €220/month
→ Total accommodation cost: €50 (parking) + €220 (coaching) + €200 (ramp) = €470/month
→ Employer ROI: Klaus's £12K/month productivity = 2.5-week payback
→ Outcome: Klaus + Robert both employed; employer accessibility ROI exceeded
```

---

## 📊 Data Model Integration

### Shared User Model (Central to All Modules)

```json
{
  "user_id": "usr_12345",
  "email": "user@example.de",
  "phone": "030-1234567",
  "first_name": "Klaus",
  "last_name": "Mueller",
  "date_of_birth": "1972-05-15",
  
  // Disability Profile
  "disability_profile": {
    "primary_disability": "mobility",
    "secondary_disabilities": ["chronic_pain"],
    "disability_types": ["mobility", "chronic_illness"],
    "severity": "high",
    "schwerbehindertenausweis": {
      "id": "123456789",
      "issued_date": "2020-01-15",
      "expiration_date": "2030-01-15",
      "gdb_grade": 50
    }
  },
  
  // Personal Budget (Module 1)
  "personal_budget": {
    "monthly_amount": 1200,
    "spent_ytd": 4500,
    "available": 7500,
    "leistungstraeger": "LAGeSo Berlin",
    "laender": "Berlin",
    "reset_date": "2024-01-01",
    "allocation_breakdown": {
      "accommodations": 300,
      "assistants": 400,
      "assistive_tech": 150,
      "unallocated": 350
    }
  },
  
  // Employment Preferences (Module 2)
  "employment_preferences": {
    "job_types": ["warehouse supervisor", "logistics", "operations"],
    "location_preferences": ["Berlin", "Brandenburg"],
    "salary_minimum": 1800,
    "work_schedule": "flexible",
    "accommodation_needs": ["accessible parking", "mobility support"],
    "assistant_needs": ["job_coaching", "independence_training"]
  },
  
  // Appeal History (Module 3)
  "appeal_history": [
    {
      "appeal_id": "appeal_567",
      "original_decision": "REJECTED",
      "appeal_outcome": "APPROVED",
      "accommodation_type": "Personal assistant funding",
      "funding_approved": 400,
      "decision_date": "2024-12-01"
    }
  ],
  
  // Assistant Marketplace (Module 4)
  "marketplace_profile": {
    "current_assistants": ["ast_123", "ast_456"],
    "total_marketplace_spend_ytd": 2400,
    "preferred_payment_method": "bank_transfer",
    "rating": 4.8,
    "reviews": 12
  },
  
  // Accommodations (Module 5)
  "accommodations": {
    "current_accommodations": [
      { "type": "parking", "cost": 50, "status": "active" },
      { "type": "mobility_coaching", "cost": 220, "status": "active" }
    ],
    "pending_accommodations": [
      { "type": "assistive_tech", "cost": 300, "status": "pending_approval" }
    ]
  },
  
  // Verification & Compliance
  "verification": {
    "email_verified": true,
    "phone_verified": true,
    "identity_verified": true,
    "gdpr_consent": {
      "health_data": true,
      "employment_data": true,
      "marketing": false,
      "third_party_sharing": true
    },
    "last_updated": "2024-12-01"
  },
  
  // System Metadata
  "created_at": "2024-06-15",
  "updated_at": "2024-12-01",
  "last_login": "2024-12-01",
  "account_status": "active"
}
```

### Shared Job/Role Model

```json
{
  "job_id": "job_890",
  "employer_id": "emp_456",
  "job_title": "Warehouse Supervisor",
  "job_description": "Lead team of 15 in logistics warehouse...",
  "location": "Berlin-Spandau",
  "salary": 2200,
  "contract_type": "permanent",
  "hours_per_week": 40,
  
  // Job Analysis Results (Module 2)
  "job_analysis": {
    "accessibility_barriers": [
      {
        "barrier_id": "bar_001",
        "barrier_type": "standing_requirement",
        "description": "Role requires 6+ hours standing per shift",
        "severity": "high",
        "affected_disabilities": ["mobility", "chronic_pain"]
      },
      {
        "barrier_id": "bar_002",
        "barrier_type": "heavy_lifting",
        "description": "Requires lifting boxes up to 25kg",
        "severity": "medium",
        "affected_disabilities": ["mobility", "strength"]
      }
    ],
    "accessibility_requirements": [
      {
        "req_id": "req_001",
        "requirement": "Sit-stand desk alternative",
        "disability_addressed": "mobility",
        "estimated_cost": 300,
        "implementation_time": "1 week"
      },
      {
        "req_id": "req_002",
        "requirement": "Lightweight tool assistance",
        "disability_addressed": "mobility",
        "estimated_cost": 100,
        "implementation_time": "2 days"
      }
    ],
    "assistant_recommendations": [
      {
        "specialization": "independence_training",
        "hours_per_week": 10,
        "estimated_cost": 220
      }
    ],
    "job_carving_score": 0.82,
    "placement_success_probability": 0.75,
    "analysis_timestamp": "2024-12-01"
  },
  
  // Accommodation Assessment Results (Module 5)
  "accommodation_assessment": {
    "assessment_id": "assess_890",
    "assessed_by": "Accommodation Planner AI",
    "recommendations": [
      {
        "accommodation": "Sit-stand desk",
        "cost": 300,
        "roi_calculation": {
          "productivity_gain": 1200,
          "payback_weeks": 2.5
        }
      }
    ],
    "total_estimated_cost": 450,
    "employer_budget": 500,
    "feasibility": "high",
    "assessment_date": "2024-12-01"
  },
  
  // Matching Data
  "matching_data": {
    "matched_users": [
      {
        "user_id": "usr_12345",
        "match_score": 0.82,
        "accommodation_cost": 450,
        "assistant_match": ["ast_123", "ast_456"],
        "placement_success_probability": 0.75
      }
    ],
    "placement_status": "matched",
    "placement_date": "2024-12-15"
  },
  
  // Employment Outcome
  "employment_outcome": {
    "user_placed": "usr_12345",
    "placement_date": "2024-12-15",
    "employment_status": "active",
    "retention_check_dates": ["2025-01-15", "2025-03-15", "2025-06-15"],
    "employer_satisfaction": 4.8,
    "employee_satisfaction": 4.9
  },
  
  "posted_date": "2024-11-15",
  "job_status": "filled"
}
```

### Shared Appeal Model

```json
{
  "appeal_id": "appeal_234",
  "user_id": "usr_890",
  "leistungstraeger": "LAGeSo Berlin",
  
  // Original Decision
  "original_decision": {
    "decision_date": "2024-10-15",
    "outcome": "REJECTED",
    "reason": "Accommodation funding not sufficiently justified",
    "original_funding_requested": 500,
    "original_accommodation_type": "Personal assistant"
  },
  
  // Appeal Analysis (Module 3)
  "appeal_analysis": {
    "case_law_precedents": [
      {
        "precedent_id": "BSG_2023_B4_11",
        "court": "Bundessozialgericht",
        "case_title": "Personal Assistant Funding—Mobility Case",
        "decision_date": "2023-04-15",
        "outcome": "APPROVED",
        "relevance_score": 0.92,
        "summary": "Personal assistant for mobility support constitutes reasonable accommodation"
      },
      {
        "precedent_id": "LSG_Berlin_S_2022_12",
        "court": "Landessozialgericht Berlin",
        "case_title": "Cost-Benefit Analysis for Accommodation Funding",
        "decision_date": "2022-11-20",
        "outcome": "APPROVED",
        "relevance_score": 0.88,
        "summary": "Employer productivity gain justifies personal assistant funding even when costs high"
      }
    ],
    "appeal_strategy": "cost_benefit_analysis",
    "strategy_summary": "Personal assistant enables €18K/month productivity as warehouse supervisor—cost-benefit ratio 3:1 favorable",
    "success_probability": 0.72,
    "recommendation": "APPEAL_LIKELY_SUCCESSFUL"
  },
  
  // Generated Documents (Module 3)
  "generated_documents": [
    {
      "document_id": "doc_001",
      "document_type": "APPEAL_LETTER",
      "language": "German",
      "file_url": "https://api.d-tech.de/documents/appeal_letter_234.pdf",
      "generation_timestamp": "2024-12-01",
      "content_sections": [
        "Introduction",
        "Cost-Benefit Analysis",
        "Case Law Precedents",
        "Employer Support Evidence",
        "Conclusion"
      ]
    },
    {
      "document_id": "doc_002",
      "document_type": "COST_ANALYSIS",
      "summary": "Personal assistant cost €400/month enables €18K/month productivity = 45:1 benefit ratio"
    }
  ],
  
  // Submission to Leistungsträger
  "leistungstraeger_submission": {
    "submission_id": "sub_001",
    "submission_date": "2024-12-01",
    "submitted_via_api": true,
    "api_integration": "Module 3 → LAGeSo OAuth 2.0",
    "receipt_timestamp": "2024-12-01T10:35:00Z",
    "expected_decision_date": "2025-02-01"
  },
  
  // Appeal Outcome
  "appeal_outcome": {
    "outcome": "APPROVED",
    "decision_date": "2025-01-15",
    "approved_funding": 400,
    "approval_reason": "Cost-benefit analysis supported by precedent—assistant funding reasonable",
    "implementation_date": "2025-02-01"
  },
  
  // Follow-Up Impact
  "impact": {
    "funding_enabled_accommodations": ["personal_assistant", "assistive_tech"],
    "employment_outcome": "user_placed_in_job",
    "employment_date": "2025-02-15",
    "retention_check": "ongoing"
  }
}
```

### Shared Assessment Model

```json
{
  "assessment_id": "assess_001",
  "employer_id": "emp_456",
  "job_id": "job_890",
  "user_id": "usr_12345",
  
  // Assessment Details
  "assessment_type": "workplace_accessibility",
  "assessment_date": "2024-12-01",
  "assessed_by": "Accommodation Planner AI",
  
  // Identified Barriers
  "identified_barriers": [
    {
      "barrier": "standing_requirement",
      "severity": "high",
      "affected_user_disabilities": ["mobility", "chronic_pain"],
      "current_workplace_state": "No accessibility provisions"
    },
    {
      "barrier": "heavy_lifting",
      "severity": "medium",
      "affected_user_disabilities": ["mobility", "strength"]
    }
  ],
  
  // Recommended Accommodations
  "accommodation_recommendations": [
    {
      "accommodation": "Sit-stand desk alternative",
      "type": "workstation_modification",
      "cost_estimate": 300,
      "implementation_time": "1 week",
      "roi_calculation": {
        "employee_productivity_gain": 1200,
        "employee_retention_benefit": 500,
        "reduced_absenteeism": 200,
        "total_monthly_benefit": 1900,
        "payback_period_weeks": 1.6
      },
      "funding_sources": ["personal_budget", "employer"],
      "personal_budget_contribution": 100,
      "employer_cost": 200
    },
    {
      "accommodation": "Lightweight tool assistance system",
      "type": "equipment_provision",
      "cost_estimate": 150,
      "implementation_time": "3 days",
      "roi_calculation": {
        "employee_productivity_gain": 500,
        "reduced_injury_risk": 300,
        "total_monthly_benefit": 800,
        "payback_period_weeks": 2.3
      }
    }
  ],
  
  // Compliance Mapping
  "compliance_mapping": {
    "sgb_ix_chapter": "§ 81 Employer Accommodation Obligation",
    "sgb_ix_satisfied": true,
    "bitv_compliance": "WCAG 2.1 AA achieved for all recommendations",
    "regional_variations": {
      "laender": "Berlin",
      "regional_specific_requirements": ["Barrier-free workplace per Berlin State standards"]
    }
  },
  
  // Leistungsträger Coordination
  "leistungstraeger_coordination": {
    "leistungstraeger": "LAGeSo Berlin",
    "pre_approval_status": "PENDING",
    "api_submission": {
      "submitted": true,
      "submission_date": "2024-12-01",
      "expected_response": "2024-12-15"
    },
    "funding_approval": {
      "approved_amount": 100,
      "approval_date": "2024-12-10",
      "funding_category": "Personal budget contribution"
    }
  },
  
  // Cost Summary
  "cost_summary": {
    "total_accommodation_cost": 450,
    "personal_budget_contribution": 150,
    "employer_cost": 300,
    "employer_roi": {
      "monthly_benefit": 2500,
      "payback_weeks": 2.0,
      "12_month_roi_percentage": 666
    }
  },
  
  // Employer Sign-Off
  "employer_approval": {
    "employer_reviewed": true,
    "employer_approved": true,
    "approval_date": "2024-12-01",
    "implementation_start_date": "2024-12-15"
  },
  
  // Implementation Tracking
  "implementation": {
    "status": "in_progress",
    "start_date": "2024-12-15",
    "completion_target": "2024-12-29",
    "implementation_steps": [
      {
        "step": "Install sit-stand desk",
        "target_date": "2024-12-15",
        "status": "completed"
      },
      {
        "step": "Provide lightweight tool assistance training",
        "target_date": "2024-12-18",
        "status": "in_progress"
      }
    ]
  }
}
```

### Shared Assistant Model

```json
{
  "assistant_id": "ast_123",
  "first_name": "Robert",
  "last_name": "Schmidt",
  "email": "robert@assistantnetwork.de",
  "phone": "030-9876543",
  
  // Qualifications & Certifications
  "qualifications": {
    "primary_specialization": "job_coaching",
    "secondary_specializations": ["independence_training", "mobility_coaching"],
    "certifications": [
      {
        "name": "German Job Coach Certification (Fachkraft für Unterstützte Beschäftigung)",
        "issuer": "BAG-UB",
        "issue_date": "2016-05-15",
        "valid_until": "2026-05-15"
      },
      {
        "name": "Mobility Assistance Specialist",
        "issuer": "German Red Cross",
        "issue_date": "2014-03-10",
        "valid_until": "2025-03-10"
      }
    ],
    "experience_years": 12,
    "training_records": [
      "Disability Awareness Training (2024)",
      "GDPR & Data Protection (2024)",
      "Communication with Deaf Users—German Sign Language (2023)"
    ]
  },
  
  // Languages & Communication
  "languages": {
    "primary": "German",
    "secondary": ["English"],
    "sign_language": "German Sign Language (DGS)"
  },
  
  // Background Check & Verification
  "background_check": {
    "status": "CLEARED",
    "check_type": "Polizeiliches Führungszeugnis",
    "cleared_date": "2024-06-15",
    "valid_until": "2026-06-15",
    "issues_found": false
  },
  
  // Marketplace Profile
  "marketplace_profile": {
    "hourly_rate": 22,
    "currency": "EUR",
    "availability": {
      "hours_per_week": 40,
      "hours_available": 15,
      "weekly_schedule": "Mon-Fri 8am-6pm, Sat flexible"
    },
    "geographic_coverage": ["Berlin", "Brandenburg", "Saxony-Anhalt"],
    "job_placement_preference": "warehouse", "logistics", "operations"
  },
  
  // Performance Metrics
  "performance": {
    "total_placements": 48,
    "successful_placements": 42,
    "placement_success_rate": 0.875,
    "average_placement_duration": "14 months",
    "retention_rate": 0.92,
    "client_rating": 4.8,
    "total_reviews": 42,
    "satisfaction_scores": {
      "communication": 4.9,
      "reliability": 4.8,
      "coaching_quality": 4.7,
      "support": 4.9
    }
  },
  
  // Current & Historical Engagements
  "current_engagements": [
    {
      "engagement_id": "eng_234",
      "user_id": "usr_12345",
      "job_id": "job_890",
      "start_date": "2024-12-15",
      "status": "active",
      "hours_per_week": 10,
      "hourly_rate": 22,
      "total_hours_to_date": 10
    }
  ],
  "historical_engagements": [
    {
      "engagement_id": "eng_001",
      "user_id": "usr_234",
      "placement_duration": "18 months",
      "placement_outcome": "SUCCESSFUL - User retained in job",
      "rating": 5.0
    }
  ],
  
  // Payment & Banking
  "payment_method": {
    "type": "bank_transfer",
    "bank_name": "Deutsche Bank",
    "account_holder": "Robert Schmidt",
    "account_verified": true
  },
  
  // Compliance & Insurance
  "insurance": {
    "professional_liability": true,
    "policy_number": "PL_2024_001234",
    "coverage_amount": 500000,
    "valid_until": "2025-12-31"
  },
  
  // Platform Status
  "platform_status": "active",
  "joined_marketplace": "2020-03-15",
  "last_updated": "2024-12-01",
  "account_verification": "complete"
}
```

---

## 🔌 API Integration Specifications

### Authentication & Authorization (OAuth 2.0)

**Overview:** All module-to-module and partner integrations use OAuth 2.0 for secure authentication.

```
Authorization Flow:
1. User logs in to d-tech dashboard once
2. Central OAuth server issues access token + refresh token
3. Token valid across all 5 modules
4. Modules validate token + check scopes
5. Refresh token auto-renews access (expires every 24 hours)
```

**OAuth Scopes**
```
read:personal_budget        → Can read user personal budget data
write:personal_budget       → Can update budget allocation
read:job_data              → Can read job analysis results
write:job_data             → Can create/modify jobs
read:appeals               → Can read appeal history
write:appeals              → Can submit new appeals
read:assistants            → Can search assistant marketplace
write:assistant_contracts  → Can hire assistants
read:accommodations        → Can view accommodation assessments
write:accommodations       → Can create accommodation assessments
admin:system              → System-level administrative access
```

### Module-to-Module APIs (Core REST Endpoints)

#### 1. Personal Budget API (Module 1)
```
GET /api/v1/personal-budget/{user_id}
Authorization: Bearer {access_token}
Scope required: read:personal_budget

Response: 200 OK
{
  "user_id": "usr_12345",
  "total_budget": 1200,
  "spent_ytd": 4500,
  "available": 7500,
  "monthly_reset": true,
  "leistungstraeger": "LAGeSo Berlin",
  "laender": "Berlin",
  "allocation": {
    "accommodations": 300,
    "assistants": 400,
    "assistive_tech": 150,
    "unallocated": 350
  }
}

Error responses:
401 Unauthorized       → Invalid/expired access token
403 Forbidden         → Insufficient scopes
404 Not Found         → User not found
500 Server Error      → Internal error
```

**Rate Limiting:** 100 requests/minute per module
**Cache:** 5-minute Redis cache (invalidated on budget updates)

---

#### 2. Job Carving Analysis API (Module 2)
```
POST /api/v1/job-analysis
Authorization: Bearer {access_token}
Scope required: write:job_data

Request Body:
{
  "job_id": "job_890",
  "job_title": "Warehouse Supervisor",
  "job_description": "Lead team of 15 in logistics warehouse...",
  "employer_id": "emp_456",
  "user_id": "usr_12345",
  "user_disability_profile": ["mobility", "chronic_pain"]
}

Response: 200 OK
{
  "analysis_id": "ana_001",
  "job_id": "job_890",
  "accessibility_barriers": [
    {
      "barrier": "standing_requirement",
      "severity": "high",
      "affected_disabilities": ["mobility", "chronic_pain"]
    }
  ],
  "recommended_accommodations": [
    "sit_stand_desk",
    "lightweight_tool_assistance"
  ],
  "assistant_needs": {
    "specialization_required": "independence_training",
    "hours_per_week": 10,
    "estimated_cost": 220
  },
  "job_carving_score": 0.82,
  "placement_success_probability": 0.75,
  "analysis_timestamp": "2024-12-01T10:00:00Z"
}

Error responses:
400 Bad Request        → Missing required fields
401 Unauthorized       → Invalid token
403 Forbidden         → Insufficient scopes
422 Unprocessable     → Invalid job description format
500 Server Error
```

**Webhook Trigger:** On analysis completion, trigger:
```
POST /webhook/accommodation-assessment/trigger
{
  "event": "job_analysis_completed",
  "job_id": "job_890",
  "employer_id": "emp_456",
  "accessibility_requirements": [...]
}
```

---

#### 3. Appeal Submission API (Module 3)
```
POST /api/v1/appeals/submit
Authorization: Bearer {access_token}
Scope required: write:appeals

Request Body:
{
  "user_id": "usr_890",
  "original_decision_id": "dec_234",
  "leistungstraeger": "LAGeSo Berlin",
  "accommodation_type": "personal_assistant",
  "original_funding_requested": 500
}

Response: 201 Created
{
  "appeal_id": "appeal_234",
  "user_id": "usr_890",
  "analysis_status": "in_progress",
  "case_law_precedents_found": 12,
  "success_probability": 0.72,
  "document_generation_status": "in_progress",
  "estimated_completion": "2024-12-01T12:00:00Z"
}

Webhook on completion:
POST /webhook/appeals/documents-ready
{
  "event": "appeal_documents_generated",
  "appeal_id": "appeal_234",
  "document_urls": ["https://api.d-tech.de/appeals/appeal_234.pdf"],
  "leistungstraeger_submission_ready": true
}

Error responses:
400 Bad Request        → Invalid accommodation type
401 Unauthorized       → Invalid token
404 Not Found         → Original decision not found
429 Too Many Requests  → Rate limit exceeded
500 Server Error
```

---

#### 4. Assistant Matching API (Module 4)
```
GET /api/v1/assistants/match
Authorization: Bearer {access_token}
Scope required: read:assistants

Query Parameters:
?user_id=usr_12345
&specialization=independence_training
&location=Berlin
&max_hourly_rate=25
&availability_hours_per_week=15

Response: 200 OK
{
  "matches": [
    {
      "assistant_id": "ast_123",
      "name": "Robert Schmidt",
      "specialization": "job_coaching",
      "experience_years": 12,
      "hourly_rate": 22,
      "rating": 4.8,
      "availability_match": true,
      "location": "Berlin",
      "placement_success_rate": 0.875,
      "match_score": 0.92
    },
    // ... more assistants
  ],
  "total_matches": 15,
  "average_match_score": 0.84
}

Error responses:
400 Bad Request        → Invalid location or specialization
401 Unauthorized       → Invalid token
403 Forbidden         → Insufficient scopes
404 Not Found         → User not found
500 Server Error
```

---

#### 5. Accommodation Assessment API (Module 5)
```
POST /api/v1/accommodations/assess
Authorization: Bearer {access_token}
Scope required: write:accommodations

Request Body:
{
  "job_id": "job_890",
  "employer_id": "emp_456",
  "user_id": "usr_12345",
  "user_disability_profile": ["mobility", "chronic_pain"]
}

Response: 201 Created
{
  "assessment_id": "assess_001",
  "job_id": "job_890",
  "employer_id": "emp_456",
  "assessment_status": "in_progress",
  "identified_barriers": [
    {
      "barrier": "standing_requirement",
      "severity": "high",
      "accommodation_recommendation": "sit_stand_desk",
      "cost_estimate": 300
    }
  ],
  "total_accommodation_cost": 450,
  "employer_budget": 500,
  "feasibility": "high",
  "roi_estimate": {
    "monthly_productivity_gain": 1200,
    "payback_weeks": 3.75
  },
  "leistungstraeger_coordination": {
    "pre_approval_requested": true,
    "pre_approval_status": "pending"
  },
  "estimated_completion": "2024-12-05T17:00:00Z"
}

Webhook on completion:
POST /webhook/accommodations/assessment-ready
{
  "event": "accommodation_assessment_completed",
  "assessment_id": "assess_001",
  "employer_notification_sent": true,
  "user_notification_sent": true
}

Error responses:
400 Bad Request        → Missing required fields
401 Unauthorized       → Invalid token
403 Forbidden         → Insufficient scopes
422 Unprocessable     → Employer not in d-tech system
500 Server Error
```

---

### Partner APIs (External Integrations)

#### EUTB Referral API
```
POST /api/v1/partners/eutb/referral
{
  "eutb_center_id": "eutb_001",
  "user_id": "usr_12345",
  "referral_reason": "disability_employment_support",
  "user_disability_profile": ["mobility"],
  "job_placement_goal": true
}

Response: 201 Created
{
  "referral_id": "ref_001",
  "eutb_center_id": "eutb_001",
  "referral_status": "submitted",
  "eutb_contact_expected": "within_48_hours"
}
```

#### BAG-UB Job Coach Dashboard API
```
GET /api/v1/partners/bag-ub/jobs
Authorization: Bearer {bag_ub_oauth_token}
{
  "job_coach_id": "coach_123",
  "region": "Berlin"
}

Response: 200 OK
{
  "jobs": [
    {
      "job_id": "job_890",
      "job_title": "Warehouse Supervisor",
      "d_tech_job_carving_analysis": {
        "placement_success_probability": 0.75,
        "accommodation_needs": ["sit_stand_desk", "mobility_coaching"],
        "estimated_accommodation_cost": 450,
        "assistant_recommendation": "independence_training (10 hrs/week)"
      }
    }
  ]
}
```

#### REHADAT Assistive Tech API
```
POST /api/v1/partners/rehadat/recommend
{
  "accommodation_needs": ["mobility_support", "communication_assistance"],
  "user_disability": "deaf",
  "budget_per_month": 300
}

Response: 200 OK
{
  "recommendations": [
    {
      "device_id": "dev_001",
      "device_name": "Video Relay Service",
      "cost_per_month": 120,
      "rehadat_link": "https://www.rehadat.de/hilfsmittel/...",
      "affiliate_link": "https://d-tech.de/affiliate/rehadat/dev_001"
    }
  ]
}
```

#### Leistungsträger Appeal Submission API
```
POST /api/v1/leistungstraeger/appeals/submit
Authorization: Bearer {leistungstraeger_oauth_token}
{
  "appeal_id": "appeal_234",
  "user_id": "usr_890",
  "original_decision": "REJECTED",
  "accommodation_type": "personal_assistant",
  "supporting_documents": ["https://api.d-tech.de/appeals/appeal_letter_234.pdf"],
  "case_law_precedents": ["BSG_2023_B4_11", "LSG_Berlin_2022_12"],
  "strategy_summary": "Cost-benefit analysis shows €400/month personal assistant enables €18K/month productivity"
}

Response: 201 Created
{
  "submission_id": "sub_001",
  "receipt_timestamp": "2024-12-01T10:35:00Z",
  "tracking_number": "LAGeSo_2024_001234",
  "expected_decision_date": "2025-02-01",
  "leistungstraeger_case_url": "https://lagen.berlin.de/cases/2024_001234"
}

Webhook on decision:
POST /webhook/leistungstraeger/appeal-decision
{
  "event": "appeal_decision_received",
  "appeal_id": "appeal_234",
  "decision_outcome": "APPROVED",
  "approved_funding": 400,
  "decision_date": "2025-01-15"
}
```

---

## 📋 Data Flow Examples

### Example 1: Klaus (Wheelchair User, Seeking Warehouse Supervisor Role)

**Timeline: Week 1-3**

**Day 1: Klaus signs up**
```
Klaus creates d-tech account
→ System creates shared user model in PostgreSQL
→ Klaus completes disability profile: "Mobility (wheelchair user), chronic pain"
→ Module 1 loads personal budget: €1,200/month (Berlin), €600 YTD spent, €600 available
→ System creates OAuth session token (valid across all 5 modules)
```

**Day 2: Klaus browses warehouse supervisor jobs**
```
Klaus searches: "Warehouse supervisor jobs, Berlin"
→ System shows 12 matching jobs
→ Klaus clicks on job: "Warehouse Supervisor at AccessTech GmbH"
→ Module 2 (Job Carving AI) triggered:
   1. Parse job description: "Supervise team of 15 in logistics warehouse"
   2. Call Module 1 API: GET /personal-budget/usr_12345 → €1,200/month available
   3. AI analysis identifies barriers:
      - Standing requirement (6+ hours/shift)
      - Heavy lifting (25kg boxes)
      - Mobility access (narrow warehouse aisles)
   4. AI recommends accommodations:
      - Accessible parking (€50/month)
      - Sit-stand desk alternative (€200)
      - Mobility coaching (10 hrs/week = €220/month)
      - Total: €470/month
   5. Check budget: €470 / €1,200 available = 39% utilization (FEASIBLE)
   6. AI analyzes job carving score: 0.82 (high match potential)
   7. Call Module 4 API: GET /assistants/match?specialization=independence_training → 12 matches
   8. AI job recommendation: "78% placement success probability with job coaching assistant"
```

**Day 3: Employer accessibility assessment**
```
Module 2 triggers webhook: POST /webhook/accommodations/trigger-assessment
→ Module 5 (Accommodation Planner) receives notification
→ Module 5 auto-creates accessibility assessment:
   - Job: Warehouse Supervisor
   - User: Klaus (wheelchair)
   - Identified barriers: Standing, stairs, narrow aisles
   - Recommended accommodations:
     * Accessible parking: €50/month
     * Ramp to warehouse entrance: €200 one-time
     * Sit-stand desk alternative: €200
     * Modify warehouse aisles: €5,000 capital (structural)
   - ROI analysis: Klaus is experienced supervisor → €12K/month productivity → 2-week payback
   - Leistungsträger coordination: Pre-approval request sent to LAGeSo
```

**Day 4-5: Employer reviews accessibility plan**
```
AccessTech GmbH management receives Module 5 report:
→ "Accessibility assessment ready for Warehouse Supervisor role"
→ Report shows: €250/month + €200 one-time cost (accessible parking + desk)
→ ROI calculation: Klaus's productivity = €12K/month → 1-week payback
→ Employer decision: "Accessibility ROI is excellent. Let's interview Klaus."
→ Employer approves accommodation plan in Module 5
→ Module 5 notifies Klaus: "Employer accessibility assessment complete. You're approved to interview!"
```

**Day 6: Assistant marketplace matching**
```
Klaus reviews Module 2 job recommendation → "78% placement success with job coaching"
→ Klaus wants to hire coaching assistant → Module 4 (Assistant Marketplace)
→ Module 4 search triggered: Specialization=independence_training, Location=Berlin, Budget=€220/month
→ Module 1 API call: Verify budget availability → €1,200 total, €470 for accommodations, €730 available
→ Module 4: Shows 12 coaching specialists within budget
→ Klaus reviews: "Robert—12 years warehouse experience, €22/hour, 4.9 stars, 42 successful placements"
→ Klaus hires Robert at €22/hour × 10 hours/week = €220/month
→ Module 4: Payment processed via Stripe, Robert receives contract notification
→ Module 1 updated: Budget allocation now shows €470 (accommodations) + €220 (coach) = €690/month usage
```

**Day 7-14: Interview + job coaching**
```
Klaus interviews at AccessTech GmbH
→ Robert (coaching assistant) joins call for support
→ Employer impressed by Klaus's experience + Robert's professional coaching
→ Offer extended: €2,200/month, start date December 15
→ Module 2 updated: Job status = "filled"
→ Robert starts job coaching: 10 hours/week of onboarding training
→ Module 5 implementation begins:
   - Accessible parking assigned
   - Sit-stand desk installed
   - Workflow training completed
```

**Week 3: Klaus employed**
```
Klaus starts job at AccessTech GmbH
→ Robert continues coaching: Independence training for first 4 weeks
→ Employer accommodation tracking: Parking usage = YES, Desk usage = YES, Workflow smooth
→ Module 1 budget tracking: €690/month allocation active
→ Employer satisfaction: 5.0/5.0 (accessibility ROI exceeded expectations)
→ Klaus satisfaction: 4.9/5.0 (coaching + accommodations enabled success)
→ System retention check scheduled: Day 30, 60, 90

Outcome: 2-week placement cycle (vs 8 weeks traditional)
Klaus earning €2,200/month (vs €0 unemployment)
Robert earning €880/month (vs €0 utilization from previous no-show)
Employer ROI: 1-week payback on €250/month accommodation investment
```

---

### Example 2: Petra (Deaf, Appealing Benefits Decision)

**Timeline: 1-2 months**

**Day 1: Petra's appeal situation**
```
Petra receives rejection letter from Munich Leistungsträger:
→ Appeal: "Video relay service (€100/month) unnecessary luxury"
→ Decision: "REJECTED - funding not approved"
→ Petra enters d-tech, selects Module 3 (AI Rights Consultant)
→ Module 3 loads appeal case data into shared model
```

**Day 2-3: AI case law analysis**
```
Module 3 AI analysis triggered:
→ Query German case law database: 50K precedents
→ Search terms: "deaf", "video relay", "accommodation funding", "cost-benefit"
→ AI finds 15 relevant precedents:
   1. BSG_2023_B4_11: "Video relay for hearing-dependent role = essential accommodation"
   2. LSG_Munich_S_2022_08: "Deaf customer service reps justified video relay funding"
   3. BSG_2021_B4_15: "€100/month video relay costs < €20K annual productivity benefit"
→ AI analysis:
   - Precedent match score: 0.92 (very similar cases)
   - Success probability: 72% (based on historical data)
   - Recommendation: "APPEAL LIKELY SUCCESSFUL with cost-benefit strategy"
   
Module 3 integrates with other modules:
→ Call Module 1 API: GET /personal-budget/petra → €1,400/month available, €300 YTD spent
→ Call Module 5 API: Get employer letters from Petra's current job → "Petra is top performer, video relay essential"
→ AI insight: "Video relay enables €20K/month customer service productivity—cost-benefit ratio 20:1"
```

**Day 4-5: Document generation**
```
Module 3 generates 8-page appeal document:
→ Title: "Appeal of Video Relay Accommodation Decision"
→ Content:
   1. Introduction: "Appeal focuses on cost-benefit analysis supported by recent precedents"
   2. Cost-Benefit Analysis:
      - Video relay cost: €100/month (€1,200/year)
      - Petra's customer service productivity: €20K/month
      - Ratio: 1:200 (€1 cost per €200 benefit)
   3. Case Law Section:
      - Cites 3 most relevant precedents (BSG_2023, LSG_Munich_2022, etc.)
      - Quotes: "Accommodation costs reasonable when benefit >> cost"
      - Precedent success rate: 72%
   4. Employer Support:
      - Letter from employer: "Petra's performance is exceptional, video relay essential"
      - Employer commitment: "We will co-fund video relay if personally approved funding insufficient"
   5. Regional Context:
      - Munich jurisdiction: Historically approves video relay for customer-facing roles
      - Similar recent decisions: 4 appeals approved in past 12 months
   6. Conclusion: "Appeal should be approved based on cost-benefit analysis + strong precedents"

Module 3 creates PDF + email summary for Petra's review
→ Petra reviews: "This is exactly the argument I needed"
→ Petra clicks: "Submit Appeal"
```

**Day 6: Appeal submission to Leistungsträger**
```
Module 3 → Leistungsträger API integration:
→ POST /api/v1/leistungstraeger/appeals/submit
→ Submission includes:
   - Appeal letter (AI-generated, 8 pages)
   - Cost-benefit analysis (Excel spreadsheet)
   - Case law citations (PDF with precedents linked)
   - Employer letter (PDF)
   - Petra's justification (personal statement)

Munich Leistungsträger receives submission:
→ Case officer opens d-tech submission
→ Notes: "AI-generated documents pre-formatted, case law included, cost-benefit clear"
→ Processing time reduced: 3 weeks (vs typical 6-8 weeks)
```

**Week 4-6: Appeal review**
```
Munich Leistungsträger case officer reviews:
→ Document quality: "Pre-formatted, professional, case law well-cited" ✓
→ Cost-benefit analysis: "€100/month cost vs €20K/month benefit = 20:1 ratio" ✓
→ Precedents: "Recent BSG decision (2023) supports video relay for hearing-dependent roles" ✓
→ Employer support: "Strong employer letter confirms video relay essential for performance" ✓

Decision: APPROVED
→ "Video relay accommodation (€100/month) approved for essential communication access"
→ Effective date: Immediately (expedited due to AI-generated strong case)

Module 3 receives webhook notification:
→ Petra notified immediately: "Congratulations! Your appeal was APPROVED!"
→ Module 1 updated: Petra's budget increases by €100/month
→ Module 4 triggered: "Video relay funding confirmed—you can now search for customer service jobs"
```

**Week 6-8: Petra employed with video relay**
```
Petra uses Module 2 (Job Carving AI) to analyze customer service roles
→ Module 2: "Video relay accommodation now funded—your placement success: 85%"
→ Module 2 identifies 5 customer service roles in Munich (video relay compatible)
→ Petra applies to job: "Customer Service Manager at TechCorp"
→ Module 2 → Module 5: Auto-triggers accessibility assessment
→ Module 5 → Employer: "Accessibility ROI: €20K/month productivity (1-week payback)"
→ Employer: "Hiring Petra immediately"

Petra starts job + video relay service activated
→ Week 1: Petra's customer satisfaction: 4.9/5.0 (highest in team)
→ Employer ROI: €20K/month productivity = 20-week payback on video relay cost

Outcome:
- Appeal success: APPROVED (72% AI prediction = accurate)
- Employment outcome: Placed in 2 weeks (vs typical 12 weeks)
- Appeal value created: €1,200/year (€100/month video relay funding)
- Employment value: €240K/year (€20K/month salary)
- Leistungsträger benefit: AI-generated appeals reduce manual review time 40%
```

---

## 🏗️ Shared Infrastructure

### Authentication System (OAuth 2.0 + JWT)

```
Central Authentication Server (Node.js + Express)
├── OAuth 2.0 Provider
│   ├── Authorization endpoint: /oauth/authorize
│   ├── Token endpoint: /oauth/token
│   ├── Token refresh endpoint: /oauth/refresh
│   └── Revocation endpoint: /oauth/revoke
│
├── JWT Token Structure
│   {
│     "header": {
│       "alg": "RS256",
│       "typ": "JWT"
│     },
│     "payload": {
│       "sub": "usr_12345",
│       "scope": "read:personal_budget write:job_data read:appeals",
│       "iat": 1701432000,
│       "exp": 1701518400,
│       "aud": "d-tech-api"
│     },
│     "signature": "RS256-signed"
│   }
│
└── Token Lifecycle
    ├── Access token: 24-hour expiration
    ├── Refresh token: 90-day expiration
    └── Logout revokes all tokens immediately
```

**Single Sign-On (SSO) Flow:**
1. User logs in to d-tech dashboard
2. Central auth server validates credentials (email/password, 2FA if enabled)
3. Auth server issues JWT access token + refresh token
4. User redirected to dashboard with access token in localStorage
5. All module APIs validate token + scopes before processing requests
6. Token automatically refreshed via refresh token before expiration

---

### Database (PostgreSQL + Redis)

**PostgreSQL (Frankfurt Region)**
```
Primary Tables:
├── users (1M+ rows)
│   ├── user_id (PK)
│   ├── disability_profile (JSONB)
│   ├── personal_budget (FK to budgets table)
│   └── verification_status
│
├── jobs (50K+ rows)
│   ├── job_id (PK)
│   ├── employer_id (FK)
│   ├── job_analysis (JSONB - Module 2 results)
│   ├── accommodation_assessment (JSONB - Module 5 results)
│   └── placement_outcome (FK to placements table)
│
├── appeals (100K+ rows)
│   ├── appeal_id (PK)
│   ├── user_id (FK)
│   ├── appeal_analysis (JSONB - Module 3 results)
│   ├── generated_documents (array of URLs)
│   └── outcome (JSONB)
│
├── assistants (10K+ rows)
│   ├── assistant_id (PK)
│   ├── qualifications (JSONB)
│   ├── background_check_status
│   ├── marketplace_profile (JSONB)
│   └── performance_metrics (JSONB)
│
├── accommodations (50K+ rows)
│   ├── accommodation_id (PK)
│   ├── job_id (FK)
│   ├── user_id (FK)
│   ├── assessment_data (JSONB)
│   └── implementation_status
│
└── audit_log (1M+ rows - all changes tracked)
    ├── action_type
    ├── table_modified
    ├── change_details (JSONB)
    ├── user_id (who made change)
    └── timestamp

Encryption:
├── User health data: AES-256
├── Appeal documents: AES-256
├── Assistant background checks: AES-256
└── Personal budget data: AES-256

Backup:
├── Daily snapshots to S3 (German region)
├── Point-in-time recovery: 30 days
└── Disaster recovery: 1-hour RTO, 15-minute RPO
```

**Redis Cache (Real-Time Data)**
```
Cache Keys:
├── budget:{user_id} → Personal budget (5-minute TTL)
├── job_matches:{user_id} → Job search results (1-hour TTL)
├── appeal_draft:{appeal_id} → AI-generated appeal (until submitted)
├── assistant_matches:{search_hash} → Marketplace search results (2-hour TTL)
├── accommodation_assessment:{assessment_id} → Assessment in-progress
└── user_session:{session_id} → Active login session (24-hour TTL)

Real-Time Pub/Sub Channels:
├── user:{user_id}:updates → Send notifications to user
├── job:{job_id}:analysis → Broadcast job analysis completion
├── appeal:{appeal_id}:generation → Track document generation progress
├── marketplace:{assistant_id}:contracts → Notify assistant of new contracts
└── accommodation:{assessment_id}:status → Update employer on assessment status
```

---

### Event Bus (Kafka/RabbitMQ)

```
Event Flow Architecture:
Module 1          Module 2          Module 3          Module 4          Module 5
   │                 │                 │                 │                 │
   └─────────────────┴─────────────────┴─────────────────┴─────────────────┘
                                       │
                                Event Bus (Kafka)
                                       │
     ┌─────────────────────────────────┼─────────────────────────────────┐
     ▼                                 ▼                                 ▼
Topic: user_events            Topic: job_events            Topic: appeal_events
├─ user_created               ├─ job_analysis_complete     ├─ appeal_submitted
├─ user_disability_updated    ├─ job_matched              ├─ appeal_success_predicted
├─ budget_allocated           ├─ job_carving_failed       ├─ documents_generated
└─ budget_spent              └─ job_placement_complete    └─ appeal_outcome_received

Topic: marketplace_events            Topic: accommodation_events
├─ assistant_hired                   ├─ assessment_triggered
├─ assistant_contract_ended          ├─ accommodations_recommended
├─ payment_processed                 ├─ employer_approval_received
└─ rating_submitted                  └─ implementation_complete

Event Processing:
1. Module publishes event to Kafka
2. Event broker persists event to topic
3. Interested modules subscribe to relevant topics
4. Modules process events in real-time (sub-second latency)
5. Failed processing: Retry queue (3 attempts) + dead-letter queue
6. Audit log: All events logged for compliance + troubleshooting
```

**Example Event Flow:**
```
User clicks "Analyze this job" in Module 2
│
├─→ Module 2 publishes: "job_analysis_requested" event
│
└─→ Kafka receives event:
    {
      "event_type": "job_analysis_requested",
      "job_id": "job_890",
      "user_id": "usr_12345",
      "timestamp": "2024-12-01T10:00:00Z"
    }

│
└─→ Module 2 processes job analysis (10 seconds)
    ├─→ Publishes: "job_analysis_complete" event
    │
    └─→ Kafka subscribers receive event:
        ├─ Module 1 (Budget): "Check if accommodations fit budget"
        ├─ Module 4 (Assistants): "Show matching coaches"
        ├─ Module 5 (Accommodations): "Trigger employer assessment"
        └─ Dashboard: "Notify user—analysis ready"

│
└─→ Module 5 receives "job_analysis_complete" event
    ├─→ Triggers: "accommodation_assessment_triggered" event
    └─→ Kafka subscribers:
        ├─ Module 1: "Update budget allocation for accommodations"
        └─ Leistungsträger API: "Request pre-approval of accommodation funding"
```

---

## ✅ Implementation Checklist

### Phase 1: Shared Infrastructure (Weeks 1-4)

- [ ] PostgreSQL database setup (Frankfurt region)
  - [ ] User table schema designed
  - [ ] Job table schema designed
  - [ ] Appeal table schema designed
  - [ ] Assistant table schema designed
  - [ ] Accommodation table schema designed
  - [ ] Audit log table designed
  - [ ] Database migrations tested

- [ ] Redis cache configuration
  - [ ] Cache invalidation strategy defined
  - [ ] Pub/Sub channels configured
  - [ ] Real-time data sync tested

- [ ] OAuth 2.0 authentication
  - [ ] Central auth server deployed
  - [ ] JWT token generation + validation
  - [ ] Scope-based authorization implemented
  - [ ] Token refresh logic tested

- [ ] Event bus setup (Kafka/RabbitMQ)
  - [ ] Kafka cluster deployed (3 brokers)
  - [ ] Topic creation + retention policies
  - [ ] Dead-letter queue for error handling
  - [ ] Consumer groups configured for each module

- [ ] Encryption
  - [ ] AES-256 at-rest encryption configured
  - [ ] TLS 1.3 for all APIs
  - [ ] Key management (AWS KMS) integrated
  - [ ] Encryption/decryption performance tested

- [ ] Monitoring + Logging
  - [ ] Prometheus metrics for all APIs
  - [ ] Grafana dashboards (uptime, latency, error rate)
  - [ ] ELK stack (Elasticsearch, Logstash, Kibana) for logs
  - [ ] Alerting rules configured (PagerDuty integration)

---

### Phase 2: Module Integration (Weeks 5-12)

- [ ] **Module 1 (Personal Budget) ↔ All Others**
  - [ ] GET /personal-budget/{user_id} API implemented
  - [ ] Budget data shared with Modules 2, 3, 4, 5
  - [ ] Budget validation logic (cost estimates vs available)
  - [ ] Monthly reset functionality for all Länder

- [ ] **Module 2 (Job Carving AI) ↔ Module 4 (Assistant Marketplace)**
  - [ ] POST /job-analysis endpoint fully integrated
  - [ ] Assistant need prediction algorithm trained
  - [ ] GET /assistants/match API working with Module 4
  - [ ] Webhook integration for real-time matching
  - [ ] Job carving score calculation validated

- [ ] **Module 2 (Job Carving AI) → Module 5 (Accommodation Planner)**
  - [ ] Webhook: job_analysis_complete → accommodation_assessment_trigger
  - [ ] Accessibility barrier to accommodation mapping
  - [ ] Cost estimation integration with Module 1
  - [ ] Employer notification system
  - [ ] Real-time status updates to job seeker + employer

- [ ] **Module 3 (AI Rights Consultant) → Leistungsträger**
  - [ ] OAuth 2.0 integration with Leistungsträger APIs (pilot: 3 agencies)
  - [ ] Appeal submission + document upload
  - [ ] Case law database populated (50K+ precedents)
  - [ ] Success probability prediction model trained
  - [ ] Webhook: appeal_outcome_received → update user + Module 1 budget

- [ ] **Module 4 (Assistant Marketplace) ↔ Module 5 (Accommodation Planner)**
  - [ ] Assistant capability profile linked to job types
  - [ ] Specialization-based recommendation algorithm
  - [ ] Contract creation + payment processing
  - [ ] Real-time availability matching

---

### Phase 3: Data Model Validation (Weeks 13-16)

- [ ] Shared User Model
  - [ ] All fields populated from initial signup
  - [ ] Disability profile data integrity validated
  - [ ] Personal budget data synced across all modules
  - [ ] Verification status automated (Schwerbehindertenausweis ID check)

- [ ] Shared Job/Role Model
  - [ ] Job analysis results persisted correctly
  - [ ] Accommodation recommendations linked to cost data
  - [ ] Placement outcomes tracked through 6-month retention period

- [ ] Shared Appeal Model
  - [ ] Appeal history complete + outcome tracking
  - [ ] Generated documents stored + accessible
  - [ ] Leistungsträger communication logged
  - [ ] Success rate prediction accuracy measured

- [ ] Shared Assistant Model
  - [ ] Background check status verified
  - [ ] Certifications validated against BAG-UB database
  - [ ] Performance metrics automatically calculated
  - [ ] Payment data integrated with Stripe

---

### Phase 4: Partner Integration (Weeks 17-20)

- [ ] EUTB Partnership
  - [ ] 15 pilot centers onboarded
  - [ ] Dashboard access + API credentials issued
  - [ ] Referral tracking working (25-50 referrals/center/month target)
  - [ ] Revenue recognition system implemented

- [ ] BAG-UB Partnership
  - [ ] 50 job coaches onboarded
  - [ ] Job coach dashboard deployed
  - [ ] Job carving AI accessible to coaches
  - [ ] Revenue share calculation automated

- [ ] REHADAT Integration
  - [ ] API connectivity tested + live
  - [ ] Assistive tech recommendations integrated into job analysis
  - [ ] Affiliate revenue tracking working
  - [ ] Device search volume monitored

- [ ] Leistungsträger APIs (3-agency pilot)
  - [ ] 2 agencies (Berlin, Munich) live
  - [ ] Appeal submission workflow tested end-to-end
  - [ ] Outcome notification webhook working
  - [ ] Data privacy + compliance verified

- [ ] Assistant Networks
  - [ ] 1,500 assistants onboarded
  - [ ] Background check process automated
  - [ ] Marketplace contracts system live
  - [ ] Payment processing via Stripe tested

---

### Phase 5: Compliance & Security (Weeks 21-24)

- [ ] GDPR Compliance
  - [ ] Article 9 health data handling verified
  - [ ] 72-hour breach notification protocol documented
  - [ ] Data retention policies implemented (7-10 year retention)
  - [ ] User deletion/erasure automated (30-day processing)
  - [ ] DPA (Data Processing Agreement) signed with all partners

- [ ] SGB IX Compliance
  - [ ] All 5 Länder regulations implemented
  - [ ] Personal budget regional variations tested (all 16 Länder)
  - [ ] Appeal process compliant with § 57-58
  - [ ] Accommodation recommendations compliant with § 81
  - [ ] Legal review completed + certified compliant

- [ ] BITV 2.0 Accessibility
  - [ ] WCAG 2.1 AA compliance audit completed
  - [ ] All modules tested with JAWS + NVDA screen readers
  - [ ] Keyboard-only navigation verified
  - [ ] Color contrast verified (WCAG AAA in key areas)
  - [ ] Accessibility statement published

- [ ] Security Penetration Testing
  - [ ] Third-party pen test completed (OWASP Top 10)
  - [ ] Vulnerabilities identified + remediated
  - [ ] API rate limiting + DDoS protection verified
  - [ ] Database encryption + TLS configuration validated

- [ ] Insurance
  - [ ] Professional liability policy (€1M) obtained
  - [ ] Cyber liability policy (€5M) obtained
  - [ ] Employment practices liability (€500K) obtained
  - [ ] Insurance certificates filed + current

---

### Phase 6: Launch Preparation (Weeks 25-28)

- [ ] Go-to-Market
  - [ ] Pitch deck finalized + approved
  - [ ] Partnership MOUs signed (EUTB, BAG-UB, assistants)
  - [ ] Sales playbook created + team trained
  - [ ] Customer support system deployed (Zendesk integration)

- [ ] Product
  - [ ] User onboarding flow optimized
  - [ ] Dashboard user experience tested (5 user interviews minimum)
  - [ ] Mobile responsiveness verified
  - [ ] Performance optimization (page load times <2 seconds)

- [ ] Marketing
  - [ ] Website launched + SEO optimized
  - [ ] Content marketing calendar prepared (12 months)
  - [ ] Press release drafted + media contacts identified
  - [ ] Social media accounts created (LinkedIn, Twitter, Instagram)

- [ ] Operations
  - [ ] Support team trained on all 5 modules
  - [ ] Documentation complete (user guides, API docs, compliance docs)
  - [ ] Monitoring dashboards live (Grafana)
  - [ ] Incident response playbook created

- [ ] Financial
  - [ ] Pricing finalized (employer, user, partner tiers)
  - [ ] Invoicing system automated (Stripe, Wave)
  - [ ] Revenue recognition policies documented
  - [ ] Financial forecasting model updated with early data

---

## 🔧 Troubleshooting & Support

### Common Integration Issues

**Issue 1: Budget API returns 404 (User not found)**
```
Cause: User profile not fully created
Solution:
1. Verify user_id is correct (check auth token sub claim)
2. Ensure personal budget initialized on user signup
3. Check PostgreSQL: SELECT * FROM users WHERE user_id = 'usr_xyz'
4. If missing: Trigger user profile creation webhook
```

**Issue 2: Job analysis takes >30 seconds**
```
Cause: NLP model processing slow or external API delay
Solution:
1. Check Redis cache: Is job description cached from similar analysis?
2. Monitor Module 2 CPU usage (Prometheus dashboard)
3. If CPU >80%: Scale up container replicas
4. Check LLM API latency: OpenAI response time
5. If >10s: Implement response caching
```

**Issue 3: Appeal documents not generating**
```
Cause: LLM model timeout or case law database unavailable
Solution:
1. Check case law database connection: SELECT COUNT(*) FROM precedents
2. Monitor LLM API: OpenAI token usage + rate limits
3. If rate-limited: Implement exponential backoff + queue
4. Test document generation in dev: POSTto /appeals/test-document-generation
5. Check error logs: ELK dashboard for Module 3 errors
```

**Issue 4: Leistungsträger webhook not received**
```
Cause: Appeal submission API timeout or webhook registration incorrect
Solution:
1. Verify OAuth 2.0 token is valid: Check token expiration
2. Test API connectivity: curl -X POST https://leistungstraeger-api/appeals
3. Check webhook registration: Verify webhook URL is public + reachable
4. Implement webhook retry: 3 attempts with exponential backoff
5. Debug logs: Enable verbose logging for Leistungsträger API calls
```

---

### Support Contacts

- **Technical Issues:** tech-support@d-tech.de
- **Partnership Issues:** partnerships@d-tech.de
- **Compliance Questions:** legal@d-tech.de
- **Customer Support:** support@d-tech.de

---

**Last Updated:** December 2024
**Repository:** github.com/d-tech/disability-employment-platform
**Maintained by:** d-tech core team (team@d-tech.de)
