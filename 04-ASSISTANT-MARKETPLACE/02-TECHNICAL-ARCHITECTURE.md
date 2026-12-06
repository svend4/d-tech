# Module 04: Assistant Marketplace – Vetting, Matching & Revenue Model
## Comprehensive Process & Operational Framework

**Version:** 1.0  
**Status:** Specification  
**Last Updated:** December 2024  
**Classification:** Confidential – Investor Use

---

## 1. Executive Summary

The vetting and matching system ensures qualified, trustworthy assistants are connected with disabled employees in safe, sustainable engagements. This document details credential verification procedures, the proprietary matching algorithm, quality scoring mechanisms, payment models, dispute resolution, and revenue streams.

**Key Metrics (Year 1 Pilot):**
- 500–750 assistants vetted and onboarded
- 300–450 active monthly assignments
- €1.2–1.8M total assistant payments
- 85%+ employee satisfaction target
- <2% serious incident rate

---

## 2. Credential Verification Process

### 2.1 Vetting Workflow (Multi-Stage Gate)

```
STAGE 1: Initial Application & Screening (3–5 days)
├─ Application form submission (online)
├─ Document upload: ID, CV, insurance proof, education certificates
├─ Automated compliance checks:
│  ├─ Email domain validation
│  ├─ Phone verification via OTP
│  ├─ Insurance policy verification (Haftpflichtversicherung check)
│  └─ Qualification database cross-reference (Bundesagentur für Arbeit)
├─ Manual review by platform compliance officer
├─ Interview (phone, 15–20 minutes): Communication skills, motivation, understanding of SGB IX
└─ PASS/FAIL Decision: Advance to Stage 2 or Request Additional Documentation

STAGE 2: Police Clearance & Background Check (7–14 days)
├─ Request for Erweiterte Führungszeugnis (Extended Clearance Certificate)
│  └─ Issued by: Bundesamt für Justiz (Federal Bureau of Justice)
│  └─ Specific requirement: "Clearance for employment with vulnerable populations" (§30a BZRG)
├─ Verification of reference checks (minimum 2 professional references):
│  ├─ Contacted by compliance team
│  ├─ Questions: Reliability, communication, professionalism, incident history
│  └─ Logged in secure reference database
├─ Credential verification with issuing institutions:
│  ├─ Fachkraft für Personenbegleitung (registered training centers)
│  ├─ First Aid & Safety certifications (DRK, Johanniter, Malteser)
│  └─ University/vocational degree (if claimed)
├─ Insurance verification:
│  ├─ Direct contact with Haftpflichtversicherung provider
│  ├─ Confirmation of coverage, limits, active status
│  └─ Minimum €2M coverage required; €500K for specific task exclusions
└─ PASS/FAIL Decision: Advance to Stage 3 or Request Recheck in 90 days

STAGE 3: Specialized Qualification Assessment (5–10 days)
├─ For mobility assistance specialization:
│  ├─ Practical assessment: Safe transfer techniques, body mechanics, emergency response
│  ├─ Administered by: Physical therapist or certified mobility instructor
│  ├─ Location: Platform training center or partner facility
│  ├─ Assessment duration: 2–3 hours
│  └─ Pass score: 80% minimum
├─ For cognitive/task support specialization:
│  ├─ Written and practical assessment: Task organization, documentation, problem-solving
│  ├─ Administered by: Job coach or business operations specialist
│  ├─ Assessment duration: 2–3 hours (can be hybrid/remote)
│  └─ Pass score: 75% minimum
├─ For communication support specialization:
│  ├─ Assessment: Listening skills, emotional intelligence, written communication
│  ├─ Administered by: Speech therapist or communication specialist
│  └─ Pass score: 75% minimum
├─ Training completion (online, self-paced):
│  ├─ SGB IX framework & disability awareness (2 hours)
│  ├─ Confidentiality & data protection (1 hour)
│  ├─ Workplace conduct & professionalism (1.5 hours)
│  ├─ Incident reporting & safety protocols (1 hour)
│  └─ Completion certificate required
└─ PASS/FAIL Decision: Approve for Marketplace or Conditional Approval

STAGE 4: Final Approval & Marketplace Activation (2–3 days)
├─ Background check clearance confirmed in writing
├─ Insurance documentation uploaded to secure vault
├─ NDA signature (platform terms + data protection)
├─ Tax ID verification (Steuernummer or Umsatzsteuer-Identifikationsnummer)
├─ Bank account verification (micro-deposit test, €0.01 confirmation)
├─ Profile publication on marketplace
├─ Welcome orientation call with platform support
└─ STATUS: "ACTIVE" – Ready to accept assignments
```

**Total Vetting Timeline:** 17–32 business days  
**Cost per Assistant Vetting:** €150–250 (background check: €50–75; assessments: €100–150; administration: €20–50)

### 2.2 Credential Verification Matrix

| Credential Type | Verification Method | Issuing Authority | Frequency Re-Check | Required? |
|---|---|---|---|---|
| Erweiterte Führungszeugnis | Official government certificate | Bundesamt für Justiz | Every 3 years | Yes |
| Haftpflichtversicherung | Direct insurer contact + certificate | Licensed insurance provider | Annually | Yes |
| Fachkraft für Personenbegleitung | Institution database + certificate | Registered training centers | On request | Recommended |
| First Aid/CPR | Certificate + trainer contact | DRK/Johanniter/Malteser | Every 2 years | Yes* |
| Education/Degree | Institution registrar | University/Vocational School | Once (verify only) | For claims |
| Tax Registration | Bundesfinanzdatei query | German Tax Authority | Annually | Yes |
| Bank Account | Micro-deposit test | Financial institution | Once | Yes |

*First Aid required for mobility assistance only.

### 2.3 Disqualifying Factors

**Automatic Rejection:**
- Criminal convictions for violent crime, theft, fraud, or sexual offenses
- Falsified credentials or references
- History of substance abuse affecting job performance (disclosed)
- Multiple (>3) substantiated complaints of unprofessional conduct
- Insurance denial or coverage < €2M

**Conditional Rejection (May Reapply):**
- Failure to pass specialized assessment (may retrain and reapply after 60 days)
- Incomplete documentation (may resubmit within 30 days)
- Expired certifications (may renew and reapply immediately)
- Background check under review (recheck required; 90-day hold)

---

## 3. Matching Algorithm

### 3.1 Multi-Dimensional Matching Framework

The algorithm generates a composite **Match Score (0–100)** based on weighted factors:

```
Match Score = (Specialization × 0.25) + (Availability × 0.20) + 
              (Geographic Proximity × 0.15) + (Rating & Reliability × 0.20) + 
              (Experience & Qualifications × 0.15) + (Preference Fit × 0.05)
```

### 3.2 Matching Criteria & Scoring

**A. Specialization Fit (Weight: 25%)**

Employee assistance need → Assistant specialization match

| Assistance Need | Ideal Specialization | Perfect Match Score | Acceptable Match |
|---|---|---|---|
| Mobility transfers | Mobility assistance (certified) | 100% | 70%+ |
| Task organization | Job coaching / admin support | 100% | 75%+ |
| Cognitive support | Disability counselor / job coach | 100% | 70%+ |
| Communication | Speech pathologist / communicator | 100% | 75%+ |
| Workplace navigation | Mobility assistance / orientation | 90% | 65%+ |
| General support | Generalist assistant | 80% | 60%+ |

**Algorithm Logic:**
```
specialization_score = base_match % × (years_experience / 2 + 1) × qualification_level

Where:
- base_match % = % match between job requirement and assistant specialization
- years_experience = Capped at 2 (8+ years = same as 8 years)
- qualification_level = 1.0 (standard), 1.15 (advanced cert), 1.25 (specialized trainer)

Example:
Task: Mobility assistance (100% match) + 7 years experience + certified trainer
Score = 100% × (7/2 + 1) × 1.25 = 100% × 4.5 × 1.25 = 562.5% → Capped at 100%

Task: Mobility assistance (100% match) + 2 years experience + standard cert
Score = 100% × (2/2 + 1) × 1.0 = 100% × 2.0 × 1.0 = 200% → Capped at 100%

Task: Task support needed; assistant has job coaching (95% match) + 5 years + advanced cert
Score = 95% × (5/2 + 1) × 1.15 = 95% × 3.5 × 1.15 = 382.6% → Capped at 100%

Task: Task support needed; assistant has mobility focus only (40% match)
Score = 40% × (8/2 + 1) × 1.0 = 40% × 5.0 × 1.0 = 200% → Capped at 100%
But practical relevance is low; boost applied only if employee specifically requests generalist.
```

---

**B. Availability Match (Weight: 20%)**

```
availability_score = (hours_match / hours_needed) × 100% × schedule_overlap_factor

hours_match = Minimum of [hours_needed, assistant_available_hours]
schedule_overlap_factor = Percentage of job hours that fit assistant's availability

Example 1:
Job: 25 hours/week, Mon–Fri 08:00–17:00
Assistant: 30 hours available; Mon–Fri 08:00–17:00
hours_match = MIN(25, 30) = 25
schedule_overlap = 100% (all job hours fit in assistant's schedule)
availability_score = (25/25) × 100% × 100% = 100%

Example 2:
Job: 25 hours/week, Mon–Fri 08:00–17:00 (continuous)
Assistant: 20 hours available; Mon/Wed/Thu 09:00–13:00, Sat 08:00–16:00
hours_match = MIN(25, 20) = 20
schedule_overlap = 60% (only M/W/Th mornings, 12 of 25 hours fit; Sat not preferred)
availability_score = (20/25) × 100% × 60% = 48%

Recommendation: Lower match score; might still be viable if flexible scheduling negotiable.
```

---

**C. Geographic Proximity (Weight: 15%)**

```
proximity_score = MAX(0, 100 - ((distance_km / max_distance_km) × 100))

If distance_km <= max_preferred_distance_km:
  proximity_score = 100% (baseline)
Else if distance_km <= max_distance_km (hard limit):
  proximity_score = 80% - ((distance_km - max_preferred_distance_km) / 
                            (max_distance_km - max_preferred_distance_km)) × 80%
Else:
  proximity_score = 0% (auto-excluded)

Example 1:
Job location: Berlin-Mitte (52.5200°N, 13.4050°E)
Assistant: Based in Berlin-Charlottenburg (52.5200°N, 13.2900°E) = 7 km
Max preferred distance: 10 km; Max allowed: 20 km
proximity_score = 100% (within preferred range)

Example 2:
Assistant: Based in Potsdam = 32 km
Max preferred distance: 10 km; Max allowed: 20 km
proximity_score = 0% (exceeds hard limit; auto-excluded)

Example 3:
Assistant: Based in Berlin-Lichtenberg = 13 km
proximity_score = 80% - ((13-10)/(20-10)) × 80% = 80% - 24% = 56%
Recommendation: Include in results but flag travel time consideration.
```

---

**D. Rating & Reliability (Weight: 20%)**

```
reliability_score = (average_rating / 5.0) × 100% × incident_history_factor × tenure_factor

incident_history_factor = Depends on incident count and severity:
  0 incidents in last 12 months: 1.0
  1 minor incident (schedule issue, communication): 0.95
  1 moderate incident (task quality, safety concern): 0.85
  2 minor incidents: 0.90
  1 serious incident (safety breach, breach of confidentiality): 0.5
  Any serious incident: Auto-flagged for review; needs approval before matching

tenure_factor = Time on platform:
  < 3 months: 0.8 (new assistant; less data)
  3–12 months: 0.9 (building track record)
  > 12 months: 1.0 (established reputation)

Example 1:
Rating: 4.7/5; 42 reviews; 0 incidents (12 months); 18 months tenure
reliability_score = (4.7/5.0) × 100% × 1.0 × 1.0 = 94%

Example 2:
Rating: 4.2/5; 15 reviews; 1 minor incident (6 weeks ago); 2 months tenure
reliability_score = (4.2/5.0) × 100% × 0.95 × 0.8 = 63.68%
Recommendation: Include in results but lower rank; may still match if few other options.

Example 3:
Rating: 3.8/5; 8 reviews; 1 serious incident (3 months ago); 5 months tenure
Automatic action: Flagged for compliance review; cannot be matched until cleared.
```

---

**E. Experience & Qualifications (Weight: 15%)**

```
qualification_score = (years_experience / target_years) × 100% × certification_level

target_years = Varies by complexity:
  Low complexity tasks: 2 years target
  Medium complexity: 4 years target
  High complexity: 6+ years target

certification_level:
  No formal certification (but experience): 0.8
  Standard certification (Fachkraft): 1.0
  Advanced certification (specialist trainer, additional credentials): 1.15
  Multi-specialization: 1.1

Capped at 100% if experience exceeds target significantly.

Example 1:
Task complexity: High (mobility transfers)
Assistant: 8 years experience, Fachkraft für Personenbegleitung + First Aid
qualification_score = (8/6) × 100% × 1.0 = 133% → Capped at 100%

Example 2:
Task complexity: Medium
Assistant: 2 years experience, no formal certification but good references
qualification_score = (2/4) × 100% × 0.8 = 40%
Recommendation: Lower rank; consider if no better matches available.

Example 3:
Task complexity: Low (general support, task organization)
Assistant: 1 year, completed job coaching certification
qualification_score = (1/2) × 100% × 1.0 = 50%
Recommendation: May be acceptable if other factors strong.
```

---

**F. Preference Fit (Weight: 5%)**

Soft matching factors (employee's stated preferences):

```
preference_score = Base 70% + Bonuses for:
  + 5% if gender matches preference
  + 5% if assistant has worked in same industry
  + 5% if assistant has previous positive review mentioning similar task
  + 3% if communication style (formal vs. friendly) matches preference
  + 2% if language fluency exceeds minimum requirement
  - 10% if preference violated (e.g., employee prefers female assistant, candidate is male;
            applies only if preference marked as dealbreaker)

Example 1:
Employee: "Prefer female assistant, tech-savvy, formal professional style"
Assistant: Female, worked in tech company (1 year), formal communication style, fluent German + English
preference_score = 70% + 5% (gender) + 5% (industry) + 5% (communication) + 2% (language) = 87%

Example 2:
Employee: "Must have previous manufacturing experience (dealbreaker)"
Assistant: No manufacturing background
preference_score = 70% - 10% = 60%
Recommendation: May be excluded if other good matches available.
```

---

### 3.3 Composite Matching Algorithm – Full Example

```
SCENARIO:
Employee (Klaus Weber, Munich):
- Needs: 25 hours/week mobility assistance + task support
- Workplace: Siemens manufacturing facility, Munich-East, Mon–Fri 08:00–17:00
- Max distance: 15 km (preferred), 25 km (absolute limit)
- Preferences: Experienced, female preferred (not dealbreaker), formal style
- Budget: €25/hour
- Complexity: High (medical mobility component)

CANDIDATES:

Candidate 1: Maria Hoffmann (Berlin-based)
- Specialization: Mobility assistance (certified) → 100%
- Availability: 30 hours/week; Mon–Fri 08:00–17:00 → 100%
- Proximity: 350 km away → 0% (auto-excluded; exceeds hard limit)
- Outcome: NOT MATCHED (geographic disqualifier overrides all other scores)

Candidate 2: Thomas Richter (Munich-Nymphenburg, 12 km away)
- Specialization: Mobility assistance + job coaching; 7 yrs; certified trainer
  Score: 100% × (7/2 + 1) × 1.25 = 100%
- Availability: 25 hours/week; Mon–Fri 08:00–17:00
  Score: (25/25) × 100% × 100% = 100%
- Proximity: 12 km from workplace; preferred max 15 km
  Score: 100%
- Rating: 4.8/5; 38 reviews; 0 incidents (12 months); 18 months tenure
  Score: (4.8/5) × 100% × 1.0 × 1.0 = 96%
- Experience/Qualifications: 7 yrs; certified trainer
  Score: (7/6) × 100% × 1.25 = 145% → Capped at 100%
- Preferences: Male (employee prefers female, not dealbreaker)
  Score: 70% (preference not met; no bonus)

COMPOSITE SCORE (Thomas):
= (100 × 0.25) + (100 × 0.20) + (100 × 0.15) + (96 × 0.20) + (100 × 0.15) + (70 × 0.05)
= 25 + 20 + 15 + 19.2 + 15 + 3.5
= 97.7 out of 100

Candidate 3: Sandra Mueller (Munich-Bogenhausen, 8 km away)
- Specialization: Mobility assistance; 4 yrs; Fachkraft (standard cert)
  Score: 100% × (4/2 + 1) × 1.0 = 100%
- Availability: 20 hours/week; flexible but not exactly Mon–Fri 08:00–17:00
  Score: (20/25) × 100% × 80% = 64%
- Proximity: 8 km; well within preferred range
  Score: 100%
- Rating: 4.3/5; 22 reviews; 1 minor incident (8 weeks ago); 10 months tenure
  Score: (4.3/5) × 100% × 0.95 × 0.9 = 73.4%
- Experience/Qualifications: 4 yrs; standard cert
  Score: (4/6) × 100% × 1.0 = 66.7%
- Preferences: Female; formal communication style
  Score: 70% + 5% (gender) + 5% (communication) = 80%

COMPOSITE SCORE (Sandra):
= (100 × 0.25) + (64 × 0.20) + (100 × 0.15) + (73.4 × 0.20) + (66.7 × 0.15) + (80 × 0.05)
= 25 + 12.8 + 15 + 14.68 + 10.005 + 4
= 81.485 out of 100

RANKING:
1. Thomas Richter: 97.7/100 ← Recommended
2. Sandra Mueller: 81.5/100 ← Consider as backup
```

**Algorithm Output:** Platform presents ranked list; employee selects preferred assistant or requests platform recommendation.

---

## 4. Quality Scoring & Continuous Monitoring

### 4.1 Ongoing Quality Metrics

Each assignment is monitored against SLAs:

| Metric | Target | Consequence |
|---|---|---|
| Punctuality | 98%+ on-time arrivals | <95%: warning; <90%: suspension |
| Responsiveness | <2-hour reply to messages | >4 hours: incident log; persistent: rating reduction |
| Task Completion | 95%+ tasks completed as requested | <90%: review meeting; <80%: termination |
| Client Satisfaction | 4.0+/5.0 average | <3.5: performance plan; <3.0: termination |
| Incident-Free | 0 safety/confidentiality breaches | 1 serious: 30-day suspension; 2+: permanent |
| Communication Quality | Professional tone in writing/calls | Unprofessional behavior: warning → suspension |
| Credential Maintenance | All certifications current | Lapsed certification: auto-suspend until renewed |

### 4.2 Incident Reporting & Investigation

**Low-Severity Incidents** (Schedule conflict, minor communication issue):
- Self-reported or via employee feedback
- Logged in assistant's record
- Pattern monitoring: 3+ minor incidents in 90 days → Review meeting
- No impact on current rating unless pattern emerges

**Moderate-Severity Incidents** (Missed assignment, quality complaint, boundary concern):
- Investigation within 48 hours
- Interview with assistant and employee
- Root cause analysis
- Corrective action plan required (if continuation approved)
- Rating impact: -0.1–0.3 from average
- Record flagged for future matches; possible suspension if repeated

**Serious-Severity Incidents** (Breach of confidentiality, safety risk, unethical conduct, theft/fraud allegation):
- Immediate investigation (within 24 hours)
- Provisional suspension pending outcome
- Legal/compliance review
- Possible police referral
- Termination from platform if substantiated
- Record retained for 10 years; assistance to law enforcement as needed

**Dispute Resolution Process:**
1. Employee and assistant submit written accounts (48-hour window)
2. Platform mediator reviews (independent, trained third party)
3. Mediation meeting (if both parties consent; 1–2 hours)
4. Written decision issued within 5 business days
5. Appeal option available; escalation to external arbitration (German Schiedsamt) if unresolved
6. 90-day lookback period for future matching decisions

---

## 5. Revenue Model & Payment Processing

### 5.1 Revenue Streams

**A. Marketplace Commission (Primary)**

| Revenue Component | Rate | Rationale |
|---|---|---|
| Placement Commission | 10–15% of contract value | One-time, upon assignment confirmation |
| Monthly Subscription (Assistants) | €2.50–5.00/month | Platform access, payment processing, support |
| Monthly Subscription (Employees) | €0–3.00/month (freemium model) | Optional premium features (advanced matching, analytics) |
| Premium Services (Employers) | €50–100/month | Multi-employee management, compliance reporting |

**Financial Projection (Year 1 Pilot – Berlin & NRW):**

| Metric | Conservative | Moderate | Optimistic |
|---|---|---|---|
| Active Assistants (avg.) | 450 | 650 | 850 |
| Monthly Assignments | 300 | 450 | 600 |
| Avg. Contract Value/Assignment | €3,500 | €4,200 | €5,000 |
| Monthly Placement Commission (12.5% rate) | €13,125 | €23,625 | €37,500 |
| Subscription Revenue (Assistants): 450 × €3.50/mo | €1,575 | €2,275 | €2,975 |
| Subscription Revenue (Employees): 300 × €1.50/mo | €450 | €675 | €900 |
| **Total Monthly Revenue** | **€15,150** | **€26,575** | **€41,375** |
| **Annual Revenue (Year 1)** | **€181,800** | **€318,900** | **€496,500** |

**B. Transaction Fees (Payment Processing)**

- 2–3% per invoice processed (covers Stripe/Wise fees + platform overhead)
- Example: €4,200 contract → €84–126 platform fee

**C. Premium Features (Future Revenue)**

- Advanced matching dashboard (assistants): €10–15/month
- Employer integration & compliance reporting: €100–150/month
- API access for large employers: Custom pricing (€500–2,000/month)

### 5.2 Payment Flow & Revenue Recognition

```
PAYMENT TIMELINE:

Week 1–2: Assignment Activated
├─ Employee and assistant sign assignment agreement
├─ Employer notified (no health data shared)
└─ Assignment marked as "active" in system

Week 3–4: First Service Period Completed
├─ Assistant logs hours (platform time-tracking or manual timesheet)
├─ Employee verifies hours (within 48 hours; can dispute)
├─ Invoice generated by platform (includes assistant ID, hours, rate, tasks)
└─ Employee approves invoice (payment ready)

Week 4–5: Payment Processed
├─ Payment deducted from Employee's SGB IX budget
│  └─ For self-managed budget: Employee transfers funds to assistant's account
│  └─ For agency-managed budget: Agency coordinates payment
├─ Platform processes payment to assistant's bank account
│  └─ Withdrawal of platform commission (12.5% of contract value)
│  └─ Payment method: SEPA bank transfer (1–2 business days)
│  └─ Assistant receives 87.5% of billed amount
└─ Platform retains commission (€525 on €4,200 assignment)

Week 5–6: Completion & Review
├─ Post-assignment survey sent to employee and assistant (optional)
├─ Ratings and reviews submitted (if applicable)
├─ Relationship history updated
└─ Payment confirmed in platform ledger; revenue recognized

Ongoing (Monthly):
├─ Subscription fees collected (€3–5 per assistant; €1–3 per employee)
└─ Reconciliation: Verify budget deductions match SGB IX tracking systems
```

### 5.3 Payment Method & Processing

**Assistants (Payees):**
- Primary: SEPA bank transfer (Germany-based accounts preferred; EU supported)
- Alternative: Wise TransferWise (for international accounts)
- Frequency: Monthly or bi-monthly (configurable)
- Turnaround: 1–3 business days after invoice approval
- Minimum payout: €20 (holds if below threshold; rolls into next month)
- Tax: Assistant responsible for self-reporting (Freiberufler/Gewerbetreibender); platform does not withhold

**Employees (Payers):**
- Primary: Deduction from SGB IX personal budget (via Träger or direct payment)
- Payment method: Bank transfer from employee's account or via Träger
- Frequency: Monthly with monthly invoice submission to Träger
- Proof of payment: Invoice + timesheet + assignment confirmation
- Budget reconciliation: Automatic sync with Träger system (if API available)

**Platform (Recipient):**
- Commission collected via Stripe or Square (online payment gateway)
- Subscription fees via recurring billing (credit card, SEPA direct debit)
- Payout: Monthly to platform bank account (Wise, German business bank)

### 5.4 Invoice Structure & Documentation

```
SAMPLE INVOICE (Sent to Employee & Träger for Reimbursement)

Marketplace Invoice
─────────────────────────────────────────────
Date: 30 November 2024
Invoice ID: INV-MUN-2024-001523
Assignment ID: ASSIGN-MUN-2024-001523

BILLED TO:
Klaus Weber (EMP-MUN-2024-004521)
Ludwigstrasse 15, 80539 Munich, Germany
Budget ID: BUDGET-MUN-2024-004521
Träger: Agentur für Arbeit München

SERVICES PROVIDED:
Assistentin: Maria Hoffmann (AS-MUN-2024-001456)
Assistance Type: Mobility support & task organization
Period: 1–30 November 2024
Days Worked: 20 (Mon–Fri, 4 weeks)
Hours Logged: 100 hours

BREAKDOWN:
Nov 1–7: 25 hrs × €24.00/hr = €600.00
Nov 8–14: 25 hrs × €24.00/hr = €600.00
Nov 15–21: 25 hrs × €24.00/hr = €600.00
Nov 22–30: 25 hrs × €24.00/hr = €600.00

SUBTOTAL: 100 hours × €24.00/hr = €2,400.00

DEDUCTIONS / ADDITIONS:
Travel allowance (car mileage): +€75.00
(5 km × 20 days × €0.75/km)

TOTAL BILLED TO EMPLOYEE: €2,475.00

PAYMENT TO ASSISTANT (87.5% after platform commission):
Gross: €2,475.00
Platform Commission (12.5%): -€309.38
Assistant Receives: €2,165.62

PAYMENT DETAILS:
Transfer to: Maria Hoffmann
Bank: Deutsche Bank AG
IBAN: DE89370400440532013000
BIC: COBADEFFXXX
Reference: INV-MUN-2024-001523

NOTES:
- Invoice valid for SGB IX reimbursement from Agentur für Arbeit
- Träger will reimburse Klaus Weber within 14 days (standard timeline)
- Klaus must retain this invoice + timesheet for Träger audit
- Travel costs subject to actual mileage; reimbursement at standard German rate (€0.75/km)
- No additional taxes withheld; assistant responsible for self-reporting

STATUS: PENDING EMPLOYEE APPROVAL
Approval Deadline: 2 December 2024
─────────────────────────────────────────────
```

**Documentation Required for Träger:**
1. Invoice (as above)
2. Timesheet signed by both parties
3. Assignment agreement (copy)
4. Assistant's qualification summary (1 page)
5. Employee's work schedule confirmation

---

## 6. Dispute Resolution & Service Level Agreements (SLAs)

### 6.1 SLA Framework

| SLA Category | Commitment | Consequence |
|---|---|---|
| Response Time | Platform responds to inquiry within 2 business hours (8 AM–6 PM CET, Mon–Fri) | Failure: 10% discount on next monthly subscription |
| Matching Timeline | Provide 3+ qualified matches within 5 business days | Failure: €50 credit; free month if >15 days |
| Payment Processing | Payout to assistant within 2 business days of approval | Failure: 2% late-payment penalty applied to platform (not assistant's fault) |
| Incident Investigation | Serious incident investigated within 24 hours | Failure: Automatic escalation to external arbitrator |
| Conflict Resolution | Mediation decision issued within 5 business days | Failure: Automatic escalation; both parties can appeal |
| Privacy/Data Breach | Notification of any data breach within 48 hours | Failure: Regulatory fine; platform liable |

### 6.2 Dispute Resolution Process

**Low-Severity Disputes** (Schedule conflict, minor quality issue):
```
Step 1: Self-Resolution (24–48 hours)
├─ Employee and assistant communicate directly via platform messaging
├─ Attempt to reach mutual agreement
└─ If resolved, documented in assignment notes

Step 2: Platform Mediation (if unresolved after 48 hours)
├─ Customer support agent reviews communication history
├─ Proposes solution (rescheduling, partial refund, etc.)
├─ 72-hour window to accept or escalate
└─ If accepted: Documented and closed
```

**Medium-Severity Disputes** (Missed assignment, quality complaint):
```
Step 1: Formal Complaint Filing (within 7 days of incident)
├─ Employee submits written complaint with supporting evidence
├─ Platform confirms receipt within 24 hours
└─ Assistant has 48 hours to respond

Step 2: Investigation (5–7 business days)
├─ Platform investigator interviews both parties
├─ Reviews documentation (timesheets, messages, photos, etc.)
├─ Consults relevant experts if needed
└─ Proposes resolution (refund, reassignment, corrective action)

Step 3: Resolution
├─ Both parties review proposed outcome
├─ 48-hour acceptance window
└─ If accepted: Implemented within 5 business days
└─ If declined: Escalate to mediation/arbitration
```

**Serious Disputes** (Safety concern, breach of confidentiality, payment fraud):
```
Step 1: Immediate Action (within 24 hours)
├─ Provisional suspension of assignment
├─ Notification to both parties
└─ Escalation to compliance & legal team

Step 2: Investigation (10–15 business days)
├─ Formal interviews with both parties
├─ Document review and expert consultation
├─ Possible regulatory/police involvement
└─ Legal assessment of liability

Step 3: Decision & Enforcement
├─ Formal written decision issued
├─ Appeal rights explained (10-day window)
└─ Enforcement actions (refund, suspension, termination)

Step 4: Appeal/Arbitration (if unresolved)
├─ Case escalated to external arbitrator
├─ German Schiedsamt (mediation/arbitration office) engaged
├─ Formal hearing (if requested; 20–30 days)
└─ Binding arbitration decision
```

### 6.3 Refund & Compensation Policy

**Employee Protections:**
- 7-day money-back guarantee if extremely dissatisfied (full refund of placement commission)
- 50% refund if assistant doesn't meet stated qualifications/experience
- Pro-rata refund if assignment terminated early (assistant's fault): (remaining_days / total_days) × contract_value
- 100% refund for safety incidents or confidentiality breaches

**Assistant Protections:**
- Full payment for hours worked, even if assignment terminated early
- 50% payment for partial hours if employee cancels <24 hours notice
- No payment forfeiture for SLA delays not assistant's fault
- Dispute resolution if payment withheld without justification

---

## 7. Partnership Integration

### 7.1 EUTB Counselor Integration

**Erwerbstätigen-Unterstützungs-Betriebe (EUTB) are independent counseling centers under SGB IX that advise disabled employees on benefits, accommodations, and services.**

```
INTEGRATION POINTS:

1. Referral Channel
   ├─ EUTB counselors can refer clients to marketplace
   ├─ Referral tracking: Platform notes which EUTB sourced client
   └─ Performance incentive: €5–10 referral bonus per active assignment
      (optional; depends on EUTB partnership agreement)

2. Data Sharing (with Consent)
   ├─ EUTB can access client's assistance needs summary (anonymized)
   ├─ EUTB notified when client's budget is approaching limit
   └─ No health data shared; only functional needs and budget status

3. Training & Certification
   ├─ EUTB staff may attend platform orientation (1–2 hours)
   ├─ Co-branded training materials (SGB IX + marketplace)
   └─ EUTB becomes "preferred partner" with branding/listing

4. Joint Employer Outreach
   ├─ EUTB + Platform conduct joint webinars for employers
   ├─ Co-branded employer toolkit
   └─ Revenue share: 10% of employer subscriptions sourced by EUTB
```

### 7.2 Job Coach Integration

Job coaches (Jobcoaches) support disabled employees in securing and maintaining employment.

```
INTEGRATION:

1. Complementary Services
   ├─ Job coach provides career counseling & onboarding support
   ├─ Marketplace provides ongoing personal assistance
   └─ Both essential for comprehensive employment support

2. Coordination Protocol
   ├─ Initial meeting: Job coach + employee + marketplace coordinator
   ├─ Shared assessment: Identify assistance needs beyond job coaching
   ├─ Monthly check-in: Job coach + assistant (optional) + employee
   └─ Exit planning: Job coach helps transition when assistance no longer needed

3. Data Sharing
   ├─ Job coach can see summary of assistance assigned
   ├─ Not detailed health info; functional needs only
   ├─ Job coach can recommend changes to assistance plan
   └─ GDPR consent required; employee must authorize

4. Pricing
   ├─ Job coaching: Funded separately via Agentur für Arbeit
   ├─ Personal assistance: Funded via SGB IX personal budget
   └─ No revenue sharing; complementary services
```

### 7.3 Employer Integration Portal

Large employers (Siemens, Daimler, Bosch, etc.) need visibility into accommodations for their disabled employees.

```
EMPLOYER DASHBOARD FEATURES (Read-Only):

1. Accommodation Tracking
   ├─ Employee ID: [Anonymized/Role-based ID]
   ├─ Assistance Type: "Mobility support" (no medical detail)
   ├─ Hours/Week: 20 hours
   ├─ Start Date: 1 January 2024
   ├─ Status: Active
   └─ No: Health conditions, specific diagnosis, budget amounts, assistant name, ratings

2. Compliance & Reporting
   ├─ Annual compliance report: Accommodations provided, distribution by type
   ├─ Attestation: "Platform-assisted employees have [X%] retention rate vs. [Y%] baseline"
   ├─ ISO 26000 / CSRD ESG reporting support
   └─ No personal data exposed; aggregated metrics only

3. Incident & Safety
   ├─ Employer notified of safety incidents in workplace (not personal info)
   ├─ Example: "Mobility assistance-supported employee had fall; assistance plan reviewed"
   ├─ No blame assigned to employer; purely informational
   └─ Employer can request accommodation modification if needed

4. Subscription & Pricing
   ├─ Employer subscription: €100–150/month
   ├─ Covers up to 50 employees initially
   ├─ Annual contract with volume discounts (€900–1,200/year)
   └─ Support included: Onboarding, compliance helpdesk, quarterly business review
```

---

## 8. Summary & Key Success Factors

**Vetting & Matching Success Metrics (Year 1):**
- 500–750 assistants successfully vetted & activated
- <0.5% false-positive matches (poor fit requiring termination)
- <2% serious incident rate
- 85%+ employee satisfaction
- 80%+ assistant satisfaction
- Average time-to-match: 5–7 days
- Match acceptance rate: 70–80% (employees accept 1st–2nd recommendation)

**Revenue & Unit Economics (Year 1):**
- Average contract value: €4,200 (25 hours/week × €21/hour × 8 weeks)
- Placement commission (12.5%): €525 gross revenue per assignment
- Subscription revenue: €1,575–2,275/month (assistants) + €450–675/month (employees)
- Blended cost per assignment (vetting, matching, support, payment): €150–200
- Gross margin per assignment: 65–75%

**Risk Mitigation:**
- Comprehensive insurance requirements (€2M+ Haftpflichtversicherung)
- Multi-stage vetting with police clearance
- Real-time rating/incident monitoring
- Dispute resolution SLAs with arbitration backstop
- GDPR/privacy compliance embedded in operations

---

**Document Version:** 1.0  
**Last Reviewed:** December 2024  
**Classification:** Confidential – Investor Use
