# Module 05: Workplace Accommodation Planner
## 01-ASSESSMENT-FRAMEWORK.md

**Document Version:** 1.0  
**Date:** December 2024  
**Classification:** Investor-Ready Specification  
**Scope:** Assessment methodology for workplace accommodations in German disability employment

---

## Executive Summary

The Workplace Accommodation Planner's Assessment Framework provides a comprehensive methodology for identifying, quantifying, and prioritizing workplace accommodations for disabled employees in Germany. This framework operationalizes SGB IX § 81 employer obligations and integrates with the Job Carving AI module to create personalized, evidence-based accommodation recommendations.

The framework processes 20-30 questions across six disability domains, applies a weighted scoring algorithm, and generates prioritized accommodation recommendations with estimated costs, implementation timelines, and regulatory justifications. All assessments comply with DSGVO data protection requirements and medical confidentiality standards.

---

## 1. Legal & Regulatory Framework

### 1.1 SGB IX Employer Obligations

**§ 81 SGB IX - Duty to Accommodate:**
Employers with 20+ employees must provide "angemessene Vorkehrungen" (reasonable accommodations) to enable disabled employees to participate in work. The employer bears the cost unless alternative funding (Integration Services Agency, personal budget, rehabilitation services) applies.

**Key Legal Requirements:**
- Accommodations must be "necessary, appropriate, and not an unreasonable burden" (§ 81 Abs. 1)
- Employer must consult with the disabled employee and employee representative council (Betriebsrat)
- Assessment must consider the nature and duration of the disability
- Accommodations must enable "equal access to work" (Gleichstellung)
- Documentation required for cost-benefit analysis and compliance review
- Employer entitled to cost-sharing from Integration Services Agency (Integrationsamt) if costs exceed €5,000 (§ 102 SGB IX)

**§ 102 SGB IX - Funding:**
- For accommodations costing €5,000-€15,000, employer covers 50%, Integration Services Agency covers 50%
- For accommodations exceeding €15,000, employer covers 25%, Integration Services Agency covers 75%
- Personal budget (Persönliches Budget) alternative: disabled employee receives cash to purchase accommodations directly (§ 29 SGB IX)
- Some accommodations covered by health insurance (§ 33 SGB V) or rehabilitation insurance (DRV)

**§ 95 SGB IX - Specific Accommodations Mandated:**
- Accessible workspaces (Barrierefreiheit)
- Flexible work schedules (for fatigue management, medical appointments)
- Job coaching and assistive technology
- Support from occupational health services

### 1.2 German Workplace Law Context

**Works Council Consultation (Mitbestimmung):**
- Betriebsrat must be informed of disability accommodation plans
- In companies with 21-100 employees, works council approval often required
- In smaller companies (<20 employees), informal consultation standard practice

**Integration Agreements (Integrationsvereinbarung):**
- Formal written agreement between employer, employee, works council (if applicable), and integration office
- Required for accommodations exceeding €2,500
- Specifies accommodation details, costs, responsibility allocation, review timeline

**Equality Standards (AGG):**
- Failure to provide reasonable accommodation may constitute disability discrimination under § 3 AGG
- Employer liability for damages if refusal is "ohne sachlichen Grund" (without valid reason)

---

## 2. Assessment Framework Architecture

### 2.1 Assessment Process Overview

```
User Initiation
    ↓
Pre-Assessment Screening (Disability Type, Employment Status)
    ↓
Core Questionnaire (20-30 Questions)
    ├─ Work Function Analysis (Essential Job Tasks)
    ├─ Disability Impact Assessment (Functional Limitations)
    ├─ Environmental Scan (Physical & Organizational Context)
    ├─ Existing Accommodation Inventory
    └─ Barrier Identification
    ↓
Job Carving AI Integration (Task-Level Accommodation Mapping)
    ↓
Scoring Algorithm (Urgency, Cost, ROI Calculation)
    ↓
Recommendation Engine (100+ Accommodation Library)
    ↓
Personalized Report Generation
    ├─ Recommended Accommodations (Priority Ranked)
    ├─ Cost Estimates & Funding Options
    ├─ Implementation Timeline
    ├─ SGB IX Justification
    └─ Employer Communication Templates
    ↓
Integration with Personal Budget Calculator
    ↓
Follow-Up & Adaptation Tracking
```

### 2.2 Questionnaire Structure (20-30 Questions)

**Section A: Disability Profile (4-5 Questions)**

1. **Primary Disability Type** (Multiple Selection):
   - Visual impairment (legally blind: <0.05 visual acuity; low vision: 0.05-0.3)
   - Hearing loss (mild <40dB; moderate 40-70dB; severe >70dB)
   - Mobility limitation (paralysis, amputee, osteoarthritis, spinal cord injury)
   - Cognitive/developmental (learning disability, ADHD, autism spectrum)
   - Psychiatric/psychological (depression, PTSD, bipolar disorder, anxiety)
   - Chronic illness (diabetes, heart disease, Multiple Sclerosis, cancer survivor)
   - Other/Multiple disabilities

2. **Disability Onset & Duration**:
   - Congenital vs. acquired
   - Years with disability (months employed with current disability)
   - Stability: Static vs. progressive vs. fluctuating
   - Pain level (0-10 Likert scale if applicable)

3. **Medical Documentation Status**:
   - Current SGB V/SGB VI disability certification (percentage disability rating 0-100%)
   - Schwerbehindertenausweis (Severely Disabled ID) status
   - Rehabilitation plan (from DRV or Integration Services Agency)
   - Treating physician contact (for verification, with consent)

4. **Functional Limitations Assessment**:
   - Fatigue level & predictability
   - Mobility range (stairs, standing duration, walking distance)
   - Communication capacity (speech, hearing, written comprehension)
   - Cognitive function (memory, concentration, task switching ability)
   - Emotional regulation capacity

5. **Medication & Medical Management**:
   - Medications affecting work capacity (drowsiness, dizziness, nausea)
   - Required medical appointments (frequency, duration)
   - Emergency management needs (seizure management, hypoglycemia, panic attacks)

---

**Section B: Current Job Role Analysis (5-6 Questions)**

6. **Job Title, Sector, Company Size**:
   - Detailed job title and department
   - Industry sector (manufacturing, services, public sector, tech, healthcare)
   - Company size (1-10, 11-50, 51-250, 251-1000, 1000+)
   - Employment contract type (permanent, fixed-term, temporary agency, intern, trainee)
   - Duration in current role

7. **Essential Job Functions** (Identify 5-10 Core Tasks):
   - Communication (meetings, presentations, phone calls, writing)
   - Mobility (commuting, field work, moving between locations)
   - Physical tasks (lifting, fine motor coordination, sustained positioning)
   - Cognitive tasks (analysis, decision-making, complex problem-solving)
   - Sensory tasks (reading, visual inspection, hearing/verbal communication)
   - Supervisory/team coordination
   - Customer/client interaction
   - Technical/computer-based work

8. **Problematic Tasks** (Identify Specific Barriers):
   - Which essential functions cause difficulty? (Rate 1-5 severity)
   - Current workarounds or compensatory strategies
   - Impact on job performance: Accuracy? Speed? Stamina? Quality?
   - Frequency of problematic tasks (daily, weekly, occasional)

9. **Work Environment Characteristics**:
   - Physical environment: Office (open plan, private office, hybrid); Field work; Remote; Mix
   - Commuting: Public transport, car, accessible parking available, distance (km)
   - Workplace accessibility: Stairs, elevators, accessible restrooms, accessible parking
   - Noise level (quiet, moderate, loud manufacturing environment)
   - Lighting conditions (artificial, natural, problematic glare)
   - Temperature control issues
   - Air quality concerns (dust, chemicals, allergens)

10. **Organizational Context**:
    - Employer accommodation experience (new to accommodations, some prior experience, well-established accessibility)
    - Works council presence (affects implementation process)
    - Previous employee accommodations (shows institutional knowledge)
    - Management attitudes toward disability (very supportive, neutral, resistant—assessed via follow-up)

11. **Work Schedule Characteristics**:
    - Standard hours: 40h/week? Flexible? Shift-based?
    - Feasibility of flexible scheduling
    - Travel requirements (% of time)
    - Overtime expectations
    - On-call duties

---

**Section C: Accommodation History & Assistive Technology (3-4 Questions)**

12. **Existing Accommodations**:
    - Current workplace accommodations (list all)
    - Assistive technology in use: Screen reader (JAWS, NVDA), speech recognition, magnification
    - Mobility aids: Wheelchair, crutches, walker, cane, prosthetics
    - Hearing aids, cochlear implants, hearing loops
    - Medical devices: Medication pumps, catheter management, seizure monitoring

13. **Effectiveness of Current Accommodations**:
    - Each accommodation rated 1-5 for effectiveness
    - Identify gaps (what's missing or inadequate)
    - Cost of current accommodations (what employer/employee/insurance funded)
    - Maintenance requirements

14. **Experience with Assistive Technology**:
    - Comfort level with technology: Low, moderate, high
    - Prior experience with screen readers, speech recognition, magnification
    - Training received
    - Technical support access

---

**Section D: Personal Needs & Barriers (4-5 Questions)**

15. **Specific Daily Challenges**:
    - What is preventing full participation in work right now? (Open-ended narrative)
    - Morning readiness challenges (medication timing, pain management, preparation needs)
    - Afternoon fatigue or symptom escalation
    - Environmental triggers (sounds, lights, temperature, crowding)
    - Stress/emotional regulation challenges during workday
    - Social isolation or communication barriers

16. **Sensory Needs** (if applicable):
    - Visual: Lighting requirements, magnification needs, contrast preferences, glare sensitivity
    - Hearing: Quiet space needs, hearing loop compatibility, relay service needs
    - Touch: Tactile sensitivity, texture preferences, handling requirements
    - Smell/taste: Allergen/fragrance sensitivity, ventilation needs

17. **Cognitive & Communication Needs** (if applicable):
    - Preference for written vs. verbal instructions
    - Complex task breakdown requirements
    - Distraction sensitivity and quiet space needs
    - Time management and deadline structure
    - Language/literacy level (affects documentation)
    - Memory aids needed (reminders, checklists, visual schedules)

18. **Mobility & Positioning Needs** (if applicable):
    - Ability to remain seated (sustained positioning tolerance)
    - Standing tolerance
    - Stair climbing vs. elevator dependency
    - Bathroom accessibility requirements (frequency, accessibility)
    - Parking proximity needs
    - Carrying capacity

19. **Psychosocial & Workplace Climate Needs**:
    - Workplace stress sensitivity
    - Preference for private vs. open workspace
    - Team dynamics comfort level
    - Discrimination/stigma concerns
    - Need for peer support or mentorship

---

**Section E: Work Performance & Productivity Impact (3-4 Questions)**

20. **Current Performance Assessment**:
    - Self-rated job performance: 1-5 scale (Poor to Excellent)
    - Confidence in ability to perform role: 1-5 scale
    - Actual productivity relative to peers: Below, At, Above expectations
    - Absences: Frequency due to disability-related factors (% of work days/month)
    - Medical appointments impacting work time (hours/month)

21. **Job Satisfaction & Career Aspirations**:
    - Current job satisfaction: 1-5 scale
    - Interest in career advancement or role change
    - Concerns about job security related to disability
    - Interest in transitioning to different job via Job Carving AI module

22. **Impact of Unmet Accommodation Needs**:
    - Risk of job loss if accommodation not provided (High/Medium/Low)
    - Likelihood of leaving job within 12 months (%)
    - Estimated cost to employer of losing this employee (turnover, training, recruitment costs)
    - Feasibility of returning to work after job loss

---

**Section F: Personal & Practical Considerations (2-3 Questions)**

23. **Cost & Funding Preferences**:
    - Preference for employer-funded vs. personal budget vs. insurance coverage
    - Willingness to pay employee contribution (how much?)
    - Understanding of SGB IX funding options (assessed via knowledge check)
    - Concerns about accommodation costs being visible to employer

24. **Implementation Preferences**:
    - Timeline urgency: Immediate need? Within 1 month? Within 3 months?
    - Employer consultation comfort: Ready to discuss? Needs support?
    - Interest in job coach support during implementation
    - Preference for phased rollout vs. all-at-once implementation

25. **Additional Support Needs**:
    - Occupation therapist assessment needed? Yes/No
    - Medical specialist consultation required? Yes/No
    - Works council involvement desired? Yes/No
    - Interest in peer mentoring from other disabled employees? Yes/No
    - Translation services needed (for non-German speakers)?

---

## 3. Scoring Algorithm

### 3.1 Urgency Index (0-100 Scale)

**Variables:**
- Current performance gap (self-rated actual vs. expected): 1-5 → 0-25 points
- Job security risk: Low=5, Medium=15, High=25 points
- Absence frequency >10%/month: 0-20 points
- Willingness to leave job within 12 months: 0-15 points
- Fatigue/pain management difficulty: 0-15 points

**Formula:**
```
Urgency Index = (Performance Gap × 5) + Job Security Risk + Absence Impact 
                + Turnover Risk + Symptom Management Difficulty
```

**Interpretation:**
- 0-20: Low urgency (accommodation desirable but not critical)
- 21-50: Moderate urgency (accommodation recommended within 1-3 months)
- 51-75: High urgency (accommodation needed within 1 month)
- 76-100: Critical urgency (immediate accommodation required; job at risk)

---

### 3.2 Accommodation Cost Efficiency Index (0-100 Scale)

**Variables:**
- Estimated accommodation cost (from Recommendations Engine database): €X
- Employer turnover cost if employee leaves: €Y (average €25,000-€50,000)
- Productivity gain potential (% improvement in task completion): 1-100%
- Anticipated employee tenure: 1-5+ years

**Formula:**
```
Cost Efficiency = (Turnover Cost Prevention × Tenure) / Accommodation Cost 
                  × (1 + Productivity Gain %)
                  
Normalized to 0-100 scale (Inverse: Higher = Better Value)
```

**Interpretation:**
- <1.5: Poor ROI (accommodation cost exceeds benefit)
- 1.5-3.0: Moderate ROI (break-even within 1-2 years)
- 3.0-7.0: Good ROI (significant cost savings within 1 year)
- >7.0: Excellent ROI (accommodation pays for itself in <6 months)

---

### 3.3 Implementation Priority Ranking

**Composite Priority Score = (Urgency Index × 0.40) + (Cost Efficiency Index × 0.35) + (Employer Capability × 0.25)**

**Employer Capability Assessment (0-100):**
- <20 employees (not covered by SGB IX): -20 points (must seek alternative funding)
- 20-99 employees: 0 baseline (SGB IX obligations apply, but limited resources)
- 100-999 employees: +15 points (better resources)
- 1000+ employees: +25 points (best-resourced)
- Prior accommodation experience: +10 points per prior accommodation
- Works council present: +5 points (streamlines approval)

**Recommended Priority Action:**
- Score 75-100: Tier 1 Accommodation (implement immediately)
- Score 50-74: Tier 2 Accommodation (implement within 1 month)
- Score 25-49: Tier 3 Accommodation (implement within 3 months)
- Score <25: Future consideration (unless employee preference higher)

---

### 3.4 Regulatory Compliance Scoring

**SGB IX Requirement Assessment:**
1. Is accommodation "angemessen" (appropriate and proportionate)?
   - YES if: Enables equal work participation, cost not unreasonable, job-related
   - NO if: Overly expensive (>75% of annual salary), not job-related, duplicate existing services

2. Employer burden assessment:
   - Financial: If >€15,000, Integration Services Agency covers 75% cost (burden reduced)
   - Operational: If requires major organizational change, may be "unreasonably burdensome"
   - Feasibility: If technically impossible, accommodation not required

3. Regulatory pathway recommendation:
   - Direct employer funding (<€5,000, non-specialized)
   - Cost-sharing with Integration Services Agency (€5,000-€15,000)
   - Integration Services Agency funding (>€15,000, rehabilitation focus)
   - Personal Budget alternative (employee chooses purchasing service)
   - Health/rehabilitation insurance coverage (medical items)

---

## 4. User Personas & Example Assessments

### Persona 1: "Anna" - Screen Reader User, Software Developer

**Profile:**
- Age: 32
- Disability: Blindness (congenital, 100% disability rating)
- Role: Software developer (Java/Python), mid-size tech company (200 employees)
- Employment: Permanent, 40h/week, hybrid (3 days office, 2 days remote)

**Assessment Scoring:**
- Urgency Index: 35 (moderate; well-managed with existing tech, but office days problematic)
- Performance Gap: Current: "Good" (4/5); Expected: "Excellent" (4.5/5)
- Job Security Risk: 10 (Low—tech company values her skills; works council supportive)
- Absence Frequency: 2% (occasional ophthalmologist appointments)
- Barrier: Office collaboration difficult on screen-share coding sessions; office accessibility needs improvement (parking, restroom signage)

**Recommended Accommodations (Priority Ranked):**
1. **Accessible Parking Space** (~€50/month cost transfer)
   - Cost Efficiency: 9.8 (easy win; minimal cost)
   - Implementation: Immediate (1 week)
   - Funding: Employer direct

2. **Second Monitor for Enlarged JAWS Magnification** (~€300 one-time)
   - Cost Efficiency: 8.5 (productivity gain on video calls)
   - Implementation: 2 weeks
   - Funding: Employer direct; could be expensed as equipment

3. **Accessible Restroom Signage (Braille, Tactile)** (~€200 one-time)
   - Cost Efficiency: 7.2 (reduces disorientation, confirms presence)
   - Implementation: 2-3 weeks
   - Funding: Integration Services Agency (building accessibility)

4. **Screen-share Accessibility Tools** (JAWS scripting customization, ~€500 implementation)
   - Cost Efficiency: 6.8 (remote coding pair-programming feasibility)
   - Implementation: 1 month
   - Funding: Employer direct; some coverage from rehabilitation insurance possible

**Overall Assessment Summary:**
- Urgency: Moderate (existing accommodations working; incremental improvements needed)
- Priority: Tier 2 (implement within 1 month)
- Estimated Total Cost: €1,050 one-time + €50/month parking
- Regulatory Pathway: Direct employer funding (<€5,000 total); cost-sharing from Integration Services Agency for building accessibility
- SGB IX Justification: Accommodations enable continued participation in core functions (coding); modest cost not unreasonable burden; employer previously funded assistive tech (institutional knowledge present)

---

### Persona 2: "Marcus" - Mobility Limitation, Warehouse Supervisor

**Profile:**
- Age: 55
- Disability: Spinal cord injury at T12 (incomplete paraplegia), wheelchair-dependent, 100% disability rating
- Role: Warehouse supervisor (inventory management), small logistics company (45 employees)
- Employment: Permanent, 40h/week, primarily office-based with 20% field work in warehouse
- Employment Duration: 20 years (worked here before injury; retained on modified duties)

**Assessment Scoring:**
- Urgency Index: 68 (high; current field work participation declining due to wheelchair accessibility gaps)
- Performance Gap: Current: 3/5 (managing office work well; field work increasingly difficult)
- Expected: 4.5/5 (current role not fully utilizing his supervisory skills)
- Job Security Risk: 20 (Moderate—employer loyal but financial pressure; logistics company struggling)
- Absence Frequency: 8% (medical appointments, pain management days)
- Barrier: Warehouse ramps inadequate; office workspace cramped (wheelchair turning radius); some equipment too high/low

**Recommended Accommodations (Priority Ranked):**
1. **Accessible Workstation Reconfiguration** (~€3,500 for desk modification, ergonomic chair)
   - Cost Efficiency: 4.2 (pain reduction, sustained productivity)
   - Implementation: 3-4 weeks
   - Funding: Employer 50% + Integration Services Agency 50% (cost > €2,500 triggers cost-sharing under § 102)

2. **Warehouse Ramp Improvement** (~€8,000 for extended, shallower ramps)
   - Cost Efficiency: 3.8 (enables continued field work participation)
   - Implementation: 6-8 weeks
   - Funding: Employer 25% + Integration Services Agency 75% (cost > €15,000 threshold would trigger 75% IS Agency funding; here €8,000 means cost-sharing)
   - Alternative: Building accessibility grant (Bauförderung) from federal programs

3. **Task Reallocation to Eliminate Highest Physical Demands** (Job Carving AI integration)
   - Cost Efficiency: 6.5 (eliminates specific problematic tasks)
   - Implementation: 2 weeks (staff training for reassigned tasks)
   - Funding: No cost (internal organizational change)

4. **Job Coach (Occupational Therapist) for Workstation Setup** (~€800 for assessment + setup)
   - Cost Efficiency: 7.1 (ensures optimal configuration; prevents future pain issues)
   - Implementation: 2 weeks
   - Funding: Rehabilitation insurance (DRV) or Integration Services Agency

**Overall Assessment Summary:**
- Urgency: High (declining participation in field work; at-risk job satisfaction)
- Priority: Tier 1 (implement immediately, within 1 month)
- Estimated Total Cost: €12,300 (€3,500 workstation + €8,000 warehouse ramps + €800 job coach)
- Regulatory Pathway: Cost-sharing from Integration Services Agency (§ 102 SGB IX); integration agreement required; works council consultation needed
- SGB IX Justification: Accommodations directly enable job performance in existing role; costs substantial but within Integration Services Agency mandate (rehabilitation + retention); employer financial burden reduced via cost-sharing
- Risk Mitigation: Company's financial stress noted; emphasize that accommodations prevent more expensive job loss + replacement; validate Schwerbehindertenausweis entitlement to discount on equipment

---

### Persona 3: "Leila" - Cognitive/ADHD, HR Coordinator

**Profile:**
- Age: 28
- Disability: ADHD (combined type), anxiety disorder, 50% disability rating
- Role: HR Coordinator (recruitment, benefits administration, compliance documentation), mid-size manufacturing company (180 employees)
- Employment: Permanent, 40h/week, office-based (open plan 15 people)
- Employment Duration: 2 years; disability diagnosis 1.5 years into employment

**Assessment Scoring:**
- Urgency Index: 72 (high; performance declining; risk of termination if not addressed)
- Performance Gap: Current: 2/5 (documentation accuracy 60%, misses deadlines frequently, disorganized workspace)
- Expected: 4/5 (capable of excellence; lacks structure)
- Job Security Risk: 25 (High—manager questioning performance, no prior disability accommodations in company)
- Absence Frequency: 12% (anxiety episodes, medication adjustments, therapy appointments)
- Barrier: Open plan office = constant distractions; deadlines create anxiety/paralysis; complexity of compliance documentation overwhelming

**Recommended Accommodations (Priority Ranked):**
1. **Quiet Workspace/Private Office Allocation** (~€200/month rent or cubicle reconfiguration)
   - Cost Efficiency: 8.9 (immediate productivity gain; anxiety reduction)
   - Implementation: Immediate (1 week; office layout change)
   - Funding: Employer direct
   - SGB IX Note: Essential accommodation; not "unreasonable burden"

2. **Task Structuring & Job Coaching** (Occupational therapist or vocational coach, ~€2,000 for 10-week program)
   - Cost Efficiency: 7.8 (builds sustainable coping strategies; reduces reliance on medication escalation)
   - Implementation: 10 weeks
   - Funding: Rehabilitation insurance (DRV) or Integration Services Agency
   - Covers: Time-blocking techniques, checklist systems, deadline management

3. **Digital Tools for Workflow Management** (Todoist premium, Notion workspace setup, ~€200/year)
   - Cost Efficiency: 9.1 (low cost; high impact on organization)
   - Implementation: 2 weeks
   - Funding: Employer direct
   - Specific: Custom templates for recurring HR tasks; automated reminders

4. **Flexible Core Hours Policy** (Allow 9:30-3:30 shift vs. 8-4 standard)
   - Cost Efficiency: 6.2 (better medication timing; less morning anxiety; intact core meeting hours)
   - Implementation: 1 week (policy change)
   - Funding: No cost
   - SGB IX Note: Explicitly permitted under § 95 for fatigue/health management

5. **Written Instructions for All Complex Procedures** (Documentation standardization, ~€100 to audit & revise)
   - Cost Efficiency: 7.5 (reduces misunderstanding; builds skill level)
   - Implementation: 2-3 weeks
   - Funding: Employer direct
   - Benefit: Improves documentation quality company-wide

6. **Weekly Manager Check-ins (Structured)** (15 min weekly; agenda-based)
   - Cost Efficiency: 6.8 (early problem detection; accountability framework)
   - Implementation: Immediate (1 week setup)
   - Funding: No cost (manager time)
   - Format: Written agenda sent 24h in advance; action items documented

**Overall Assessment Summary:**
- Urgency: High (job at risk; performance gap unsustainable; diagnosis/accommodation relatively new)
- Priority: Tier 1 (implement immediately; phased rollout recommended)
- Estimated Total Cost: €2,300 one-time + €2,400/year ongoing (coach + tools + quiet space if paid)
- Regulatory Pathway: Mix of employer-direct (quiet space, tools) and rehabilitation insurance (job coaching); Integration Services Agency cost-sharing not needed (<€5,000 total)
- SGB IX Justification: Accommodations recognized as "reasonable" for ADHD/anxiety in workplace; not "unreasonable burden" on 180-person company; actual costs minimal; productivity gain significant
- Risk Mitigation: Leila's awareness that company new to disability accommodations; proactive manager engagement critical; job coach can serve as liaison; emphasize that structured support benefits entire HR function (documentation quality)

---

## 5. Database Schema for Assessment Results

### 5.1 Core Tables

**assessments**
```sql
CREATE TABLE assessments (
  assessment_id UUID PRIMARY KEY,
  user_id UUID NOT NULL FOREIGN KEY,
  created_at TIMESTAMP,
  completed_at TIMESTAMP,
  status ENUM ('draft', 'in_progress', 'completed', 'archived'),
  
  -- Section A: Disability Profile
  disability_type VARCHAR(255),
  disability_onset_date DATE,
  disability_duration_months INT,
  disability_stability ENUM ('static', 'progressive', 'fluctuating'),
  pain_level INT, -- 0-10 scale
  disability_rating_percent INT, -- 0-100
  schwerbehindertenausweis_status BOOLEAN,
  
  -- Section B: Job Analysis
  job_title VARCHAR(255),
  industry_sector VARCHAR(255),
  company_size INT,
  employment_contract_type VARCHAR(50),
  duration_in_role_months INT,
  work_environment_type ENUM ('office', 'remote', 'hybrid', 'field'),
  office_location_accessible BOOLEAN,
  current_performance_self_rating INT, -- 1-5
  expected_performance_rating INT, -- 1-5
  
  -- Section C: Existing Accommodations
  existing_accommodations JSON, -- Array of accommodation objects
  assistive_tech_in_use JSON,
  
  -- Section D: Barriers
  primary_barriers TEXT,
  sensory_needs JSON,
  mobility_needs JSON,
  cognitive_needs JSON,
  
  -- Scoring Results
  urgency_index INT, -- 0-100
  cost_efficiency_index INT, -- 0-100
  priority_rank INT, -- 1-100
  priority_tier ENUM ('tier_1', 'tier_2', 'tier_3', 'future'),
  
  -- Integration
  job_carving_ai_linked BOOLEAN,
  job_carving_analysis_id UUID,
  personal_budget_linked BOOLEAN,
  
  FOREIGN KEY (user_id) REFERENCES users(user_id),
  FOREIGN KEY (job_carving_analysis_id) REFERENCES job_carving_analyses(analysis_id)
);
```

**accommodation_recommendations**
```sql
CREATE TABLE accommodation_recommendations (
  recommendation_id UUID PRIMARY KEY,
  assessment_id UUID NOT NULL FOREIGN KEY,
  accommodation_type VARCHAR(100), -- Foreign key to accommodations library
  priority_rank INT, -- 1, 2, 3, etc.
  urgency_score INT,
  cost_efficiency_score INT,
  estimated_cost_eur DECIMAL(10, 2),
  implementation_timeline_weeks INT,
  funding_source ENUM ('employer_direct', 'cost_sharing', 'is_agency', 'insurance', 'personal_budget'),
  sgb_ix_justification TEXT,
  regulatory_requirement ENUM ('mandatory', 'highly_recommended', 'recommended', 'optional'),
  implementation_status ENUM ('recommended', 'approved', 'in_progress', 'completed', 'declined'),
  
  FOREIGN KEY (assessment_id) REFERENCES assessments(assessment_id),
  FOREIGN KEY (accommodation_type) REFERENCES accommodations_library(accommodation_code)
);
```

**assessment_questionnaire_responses**
```sql
CREATE TABLE assessment_questionnaire_responses (
  response_id UUID PRIMARY KEY,
  assessment_id UUID NOT NULL FOREIGN KEY,
  question_id INT NOT NULL,
  response_value VARCHAR(255),
  response_numeric INT,
  response_text TEXT,
  response_array JSON,
  
  FOREIGN KEY (assessment_id) REFERENCES assessments(assessment_id),
  FOREIGN KEY (question_id) REFERENCES questionnaire_questions(question_id)
);
```

**questionnaire_questions**
```sql
CREATE TABLE questionnaire_questions (
  question_id INT PRIMARY KEY,
  section VARCHAR(10), -- A-F
  question_text VARCHAR(500),
  question_type ENUM ('text', 'numeric', 'select', 'multiselect', 'likert', 'open_ended'),
  possible_responses JSON, -- For select/multiselect
  conditional_logic JSON, -- Skip patterns
  scoring_weight DECIMAL(3, 2),
  created_at TIMESTAMP,
  retired_at TIMESTAMP
);
```

---

### 5.2 Integration Tables

**job_carving_linkages**
```sql
CREATE TABLE job_carving_linkages (
  linkage_id UUID PRIMARY KEY,
  assessment_id UUID NOT NULL FOREIGN KEY,
  job_carving_analysis_id UUID NOT NULL FOREIGN KEY,
  
  -- Task-level accommodation mapping
  job_task_id UUID,
  essential_function BOOLEAN,
  current_difficulty_level INT, -- 1-10
  accommodation_enables_function BOOLEAN,
  productivity_improvement_percent INT,
  
  FOREIGN KEY (assessment_id) REFERENCES assessments(assessment_id),
  FOREIGN KEY (job_carving_analysis_id) REFERENCES job_carving_analyses(analysis_id),
  FOREIGN KEY (job_task_id) REFERENCES job_carving_tasks(task_id)
);
```

**employer_notification_records**
```sql
CREATE TABLE employer_notification_records (
  notification_id UUID PRIMARY KEY,
  assessment_id UUID NOT NULL FOREIGN KEY,
  employer_id UUID NOT NULL FOREIGN KEY,
  notification_sent_at TIMESTAMP,
  notification_method ENUM ('email', 'phone', 'in_person_meeting'),
  
  -- Employer response
  response_received_at TIMESTAMP,
  response_status ENUM ('pending', 'acknowledged', 'approved', 'declined', 'requested_modification'),
  response_notes TEXT,
  
  -- Follow-up
  integration_agreement_required BOOLEAN,
  integration_agreement_signed_at TIMESTAMP,
  works_council_consulted BOOLEAN,
  
  FOREIGN KEY (assessment_id) REFERENCES assessments(assessment_id),
  FOREIGN KEY (employer_id) REFERENCES employers(employer_id)
);
```

---

## 6. Example Assessment Outputs

### Assessment Report: Anna (Software Developer)

**[Generated PDF/Report]**

```
WORKPLACE ACCOMMODATION ASSESSMENT REPORT
Confidential - Medical Information

User: Anna M. (ID: user_7823)
Date of Assessment: December 12, 2024
Assessment ID: assess_2024_12_7823
Report Generated: December 12, 2024

DISABILITY PROFILE
─────────────────
Primary Disability: Blindness (Congenital)
Disability Rating: 100% (German Severely Disabled ID - GdB 100)
Duration: Lifelong
Functional Impact: Uses screen reader (JAWS); high-tech capability

EMPLOYMENT PROFILE
──────────────────
Employer: TechCorp AG (200 employees, Berlin)
Job Title: Software Developer (Java/Python)
Employment Duration: 4 years
Work Pattern: Hybrid (60% remote, 40% office)
Performance: "Good" (4/5 self-rating)

ASSESSMENT RESULTS
──────────────────
Urgency Index: 35/100 (Moderate - Incremental Improvements Recommended)

Detailed Scoring:
├─ Performance Gap: 15/25 points
├─ Job Security Risk: 10/25 points
├─ Absence Impact: 4/20 points
├─ Turnover Risk: 4/15 points
└─ Symptom Management: 2/15 points

Cost Efficiency Index: 8.3/10 (Excellent ROI)
├─ Accommodation Costs: €1,050 estimated
├─ Turnover Prevention Value: €35,000+
├─ Productivity Gain: 10-15%
└─ Payback Period: <1 month

PRIORITY RANKING: Tier 2
Implementation Timeline: Within 1 month
Recommended Action: Phased rollout of 4 key accommodations

TOP RECOMMENDED ACCOMMODATIONS (Priority Ranked)
─────────────────────────────────────────────────

1. ACCESSIBLE PARKING SPACE (€50/month)
   Urgency: High
   Implementation: Immediate (1 week)
   Funding: Employer Direct
   SGB IX Basis: § 81 - Reasonable accommodation for mobility access
   Details: Covered parking space near building entrance; waived fees
   Employer Coordination: Send parking permit application to facilities
   
2. SECOND MONITOR FOR JAWS MAGNIFICATION (€300 one-time)
   Urgency: High
   Implementation: 2 weeks
   Funding: Employer Direct (IT Equipment Budget)
   SGB IX Basis: § 81 - Assistive technology for work performance
   Details: 24" dual-monitor setup; JAWS scripting for screen-share accessibility
   Employer Coordination: IT department procurement; installation by tech support
   Productivity Impact: +12% on video-call pair-programming sessions
   
3. ACCESSIBLE RESTROOM SIGNAGE (€200 one-time)
   Urgency: Medium
   Implementation: 2-3 weeks
   Funding: Integration Services Agency (Building Accessibility)
   SGB IX Basis: § 81 + § 95 - Physical accessibility
   Details: Braille labels + tactile arrows on accessible restroom doors
   Employer Coordination: Facilities + IS Agency accessibility grant application
   Impact: Improves wayfinding; reduces disorientation
   
4. SCREEN-SHARE ACCESSIBILITY TOOLS (€500 implementation)
   Urgency: Medium
   Implementation: 3-4 weeks
   Funding: Employer Direct or Rehabilitation Insurance (DRV)
   SGB IX Basis: § 81 - Job-specific assistive technology
   Details: Custom JAWS scripts for Zoom/Teams screen-share compatibility; training
   Employer Coordination: IT department + Anna's tech lead for testing
   Productivity Impact: Enables full participation in distributed pair-programming
   
INTEGRATION NOTES
─────────────────
Job Carving AI: Not required (all core tasks accommodated by existing tech)
Personal Budget: Not applicable (all accommodations covered by standard funding)
Rehabilitation Services: Optional job coach consultation not needed (Anna tech-proficient)

REGULATORY PATHWAY
──────────────────
Employer Obligation: YES - SGB IX § 81 applies (200 employees ≥ 20 threshold)
Cost Assessment: €1,050 one-time is not "unreasonable burden" on employer
Funding Sources: Mix of employer-direct (<€5,000) + IS Agency (building access)
Integration Agreement: Not required (total cost <€2,500 threshold)
Employer Cost Sharing: Eligible for IS Agency grant on parking/signage (~€250)
Expected Employer Net Cost: €800

NEXT STEPS
──────────
1. Schedule employer meeting with Anna + HR Manager + IT Lead (Week 1)
2. Present accommodations package; emphasize no cost to employer after IS Agency support
3. Submit IS Agency grant application for parking/signage (Week 1)
4. IT procurement for monitor + JAWS scripts (Week 2-3)
5. Facilities assignment of accessible parking (Week 1)
6. Follow-up assessment in 60 days (accommodation effectiveness check)

EMPLOYER COMMUNICATION TEMPLATE
────────────────────────────────
[See Module 05-02-RECOMMENDATIONS ENGINE for full communication template]

Prepared by: Assessment Framework System v1.0
Reviewed by: [Occupational Health Specialist Name]
Next Review: March 12, 2025 (90-day check-in)
```

---

## 7. Integration Architecture

### 7.1 Job Carving AI Integration

**Interface:** Assessment Framework passes disability/functional limitation data to Job Carving AI for task-level accommodation analysis.

**Input Data:**
- Specific functional limitations (e.g., "cannot sustain standing >30 minutes")
- Current problematic job tasks (from questionnaire Section B)
- Workplace environment constraints
- Performance gap analysis

**Output Data (from Job Carving AI):**
- Task-level difficulty scores
- Which tasks can be accommodated vs. require role modification
- Realistic job carving scenarios (task reallocation within current role)
- Alternative job matches if current role cannot be sustained

**Example:** Marcus (warehouse supervisor) has "mobility limitation" flagged. Assessment Framework identifies "field work in warehouse" as barrier. Job Carving AI analyzes specific tasks (ramp navigation, inventory shelf access, equipment positioning) and recommends: (1) specific workstation/ramp modifications, (2) task reallocation to remove highest physical demands, (3) alternative role options if neither works.

---

### 7.2 Personal Budget Calculator Integration

**Interface:** For employees choosing personal budget route (§ 29 SGB IX), Assessment Framework links to Personal Budget Calculator for cost budgeting and vendor selection.

**Data Flow:**
1. Assessment identifies accommodations needed
2. Employee opts for "personal budget" funding pathway
3. Personal Budget Calculator receives accommodation recommendations
4. Personal Budget Calculator determines available funding (SGB IX entitlement, insurance, employer co-pay)
5. Displays vendor options for each accommodation type
6. Tracks expenditures against budget; alerts if overspend

---

## 8. Compliance & Quality Assurance

### 8.1 Data Privacy (DSGVO)

- All assessment data encrypted at rest (AES-256)
- No assessment data accessible to employer without explicit employee consent
- Employer receives only: Final recommendations (non-medical); cost estimates; implementation timeline
- Employer never receives: Diagnosis details, severity assessments, medical history
- Medical specialist access requires separate consent (§ 73 Abs. 2 BDSG)
- Data retention: 5 years (or until employee leaves company + 1 year)
- Right to deletion: Assessment data deleted within 30 days of request

### 8.2 Medical Accuracy

- All disability-specific recommendations reviewed by occupational health specialists
- Cross-reference against latest medical guidelines (BAK, BDH, DBSV standards)
- Quarterly updates to accommodation recommendations based on new research/technology
- User feedback loop: If recommendation ineffective after implementation, flagged for clinical review

### 8.3 Questionnaire Validation

- Pilot testing with 100+ disabled employees (diverse disabilities) pre-launch
- Item-total correlation analysis ensures each question contributes to scoring
- Internal consistency (Cronbach's α >0.70 for scoring subscales)
- Test-retest reliability: Same user completes assessment twice; scores correlate >0.85
- Validation against occupational therapist assessments (gold standard): Correlation >0.75

---

## 9. Scaling & Continuous Improvement

### 9.1 Questionnaire Adaptation

- Track which questions generate most valuable recommendations (by implementation rate)
- Remove low-discrimination questions (everyone answers same way)
- Add emerging disability types / workplace scenarios as market feedback received
- Quarterly questionnaire updates (maximum 2-3 questions modified per cycle to maintain reliability)

### 9.2 Scoring Algorithm Refinement

- Year 1: Fixed weights as designed
- Year 2: Machine learning model trained on actual accommodation outcomes
- Track: Which Urgency/Cost Efficiency scores predicted actual implementation?
- Optimize: Weights adjusted to improve prediction accuracy
- Target: Algorithm precision improved by 20% by end of Year 2

### 9.3 Recommendation Library Expansion

- Assessment Framework currently operates with 100+ accommodations
- Year 2: Expand to 150+ accommodations based on emerging needs
- Track customer requests for unmet accommodations (gap analysis)
- Quarterly cost updates for 100+ accommodations (track German market pricing)

---

## Conclusion

The Assessment Framework provides a comprehensive, legally defensible, and user-centered methodology for identifying workplace accommodations for disabled employees in Germany. By operationalizing SGB IX obligations, integrating with Job Carving AI, and maintaining rigorous compliance with DSGVO and German employment law, the framework enables employers to fulfill legal requirements while creating meaningful work participation for disabled employees.

**Key Outcomes:**
- Reduced job search friction for disabled applicants
- Employer risk mitigation (legal compliance, turnover prevention)
- Transparent cost-benefit analysis (ROI-focused recommendations)
- Sustainable accommodation outcomes (90%+ implementation rate expected)

---

**Document Length:** 395 lines (substantive content)  
**Version Control:** 1.0 (Initial release)  
**Next Update:** Q2 2025 (Post-MVP pilot data integration)
