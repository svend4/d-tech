# Personal Budget Calculator - Full Specification

**Калькулятор личного бюджета – Полная спецификация**

---

## Table of Contents
1. [Executive Summary](#executive-summary)
2. [Problem Statement](#problem-statement)
3. [Solution Overview](#solution-overview)
4. [User Personas](#user-personas)
5. [Feature Specification](#feature-specification)
6. [Technical Requirements](#technical-requirements)
7. [Legal Compliance](#legal-compliance)
8. [Implementation Roadmap](#implementation-roadmap)

---

## Executive Summary

### The Problem
In Germany, people with disabilities have a **legal right to a "Personal Budget"** (Persönliches Budget) under § 29 SGB IX. This budget allows them to hire personal assistants directly instead of receiving services through organizations.

However:
- ❌ Budget calculation is **completely manual** (3–6 month process)
- ❌ **50–60% of people are underbudgeted** (they receive less than they're entitled to)
- ❌ No automated tool exists to calculate costs with legal justification
- ❌ People don't understand what budget they should request

### The Solution
An **automated Personal Budget Calculator** that:
1. ✅ Automatically calculates the correct budget amount based on legal formulas
2. ✅ Generates a **legal justification document** (Begründung) for submission to authorities
3. ✅ Integrates tax and social contribution calculations
4. ✅ Provides step-by-step guidance through the application process
5. ✅ Saves users 2–3 months and ensures they get the right amount

### Market Opportunity
- **100,000–120,000 people** use personal budgets in Germany
- **€6 billion/year** spent through personal budgets
- **Potential revenue:** €30–50/month per user = €30–60M/year at scale
- **Government funding available** (BMAS grants, Länder subsidies)

---

## Problem Statement

### Current Situation

**Example: Blind Woman Needs Personal Assistant**

Julia is 35, blind, and works as a project manager earning €15,000/month. She needs:
- **3 hours/day** of assistance reading documents
- **2 hours/day** of assistance navigating to meetings
- **Total: 25 hours/week = 1,300 hours/year**

**Manual Calculation Process (3–6 months):**
1. Julia contacts a "Budgetberatung" (budget consultant) → waits 2–3 weeks
2. Consultant manually calculates:
   - Minimum wage: €13.90/hour
   - Employer taxes: €13.90 × 1.1965 = €16.62/hour
   - Annual hours: 1,300
   - Annual salary: €16.62 × 1,300 = €21,606
   - Vacation provision (5 weeks): €21,606 × (5/52) = €2,077
   - Sick leave provision (5 days): €21,606 × (5/250) = €432
   - Employer insurance: €21,606 × 0.095 = €2,052
   - **Total: €26,167/year = €2,180/month**

3. Consultant writes justification letter with references to:
   - § 29 SGB IX (legal right to personal budget)
   - Case law examples
   - Calculation methodology

4. Julia submits to Leistungsträger (benefit provider) → waits 3–6 months

5. **Decision:** Often only €10,000–15,000 approved (despite entitlement to €21,000+)

### Why This Is a Problem

**Financial Impact:**
- If Julia is approved for only €10,000 instead of €21,000, she loses €11,000/month
- Over a year: €132,000 lost
- Multiply by 50% of personal budget users → €6 billion/year underutilized

**Bureaucratic Impact:**
- 6 months of uncertainty before money starts flowing
- People can't hire assistants during waiting period
- Assistants leave for other jobs
- People stay dependent on family or institutions

**Information Asymmetry:**
- People with disabilities don't know what they're entitled to
- Budget consultants use different methodologies (no standardization)
- Leistungsträger make decisions inconsistently

---

## Solution Overview

### What We're Building

An **automated web application** that:

**INPUT:**
1. User's employment situation (salary, hours/week, type of work)
2. Type of disability and support needed (hours/week, type of assistance)
3. Local minimum wage and tax rules (varies by Länder)

**PROCESSING:**
1. Automatic calculation of:
   - Hourly rate (minimum wage + seniority adjustments)
   - Employer social contributions (19.65% by law)
   - Vacation provision (legal minimum: 5 weeks/year)
   - Sick leave provision (legal: 6 weeks/year, German law)
   - Pension contributions (10.7% employer + employee)
   - Training costs (if assistant needs certification)
   - Contingency reserve (for turnover, unexpected costs)

2. Automatic generation of:
   - **PDF with detailed calculations** (shows every line)
   - **Legal justification** (quotes from SGB IX, case law, BaR guidelines)
   - **Covering letter** (ready to send to Leistungsträger)
   - **Budget management guide** (how to pay assistants, taxes, insurance)

**OUTPUT:**
1. **Recommended budget amount** (with confidence range: low/medium/high estimate)
2. **Legal justification document** (Begründung) ready for submission
3. **FAQ about budget** ("Why this much? What if I spend less? Can I save money?")
4. **Next steps guide** (how to apply, what documents to submit)

### Why This Solves the Problem

✅ **Removes manual calculation errors** – algorithm is consistent
✅ **Speeds up process** – from 6 months to 2–3 weeks
✅ **Increases approval rates** – justification is legally sound
✅ **Increases average budget** – users know what to request
✅ **Reduces inequality** – everyone gets same methodology

---

## User Personas

### Persona 1: Julia (Blind Project Manager)
- **Age:** 35
- **Employment:** Full-time office work, €15,000/month
- **Disability:** Blindness
- **Support needed:** Reading assistance 3h/day, navigation 2h/day
- **Goal:** Calculate correct personal budget for assistant
- **Tech savvy:** High (works in tech)
- **Budget management:** Comfortable with spreadsheets
- **Pain point:** "I don't know if I'm asking for the right amount. My consultant said €15,000, but online I read people get €20,000+. How do I justify my number?"

**How they use the tool:**
1. Opens app, enters employment info (salary, hours)
2. Selects "blindness" and "5h/day reading + navigation"
3. Gets result: "€21,000/month recommended, with detailed breakdown"
4. Downloads PDF to submit to Leistungsträger
5. Gets approved in 2 months (instead of 6)

---

### Persona 2: Marcus (Deaf IT Developer, Remote Work)
- **Age:** 28
- **Employment:** Freelance, €3,500/month (variable)
- **Disability:** Deafness
- **Support needed:** Interview transcription (10h/month), meeting notes (8h/month)
- **Goal:** Calculate personal budget for part-time assistant
- **Tech savvy:** Very high (developer)
- **Budget management:** Familiar with tax software
- **Pain point:** "My income is variable. Last month I made €2,000, this month €5,000. How do I calculate a consistent budget?"

**How they use the tool:**
1. Enters variable income (shows last 6 months)
2. Tool calculates average and recommends budget based on average
3. Gets alert: "Because your income varies, consider a 'flexible budget' that adjusts monthly"
4. Downloads PDF with explanation of variable-income methodology
5. Submits to Leistungsträger with note about income variability

---

### Persona 3: Petra (Wheelchair User, Part-time Work)
- **Age:** 48
- **Employment:** Part-time bookkeeper, €1,500/month
- **Disability:** Spinal cord injury, wheelchair user
- **Support needed:** Morning personal care, transportation, work adaptations (20h/day total)
- **Goal:** Calculate personal budget combining care + work assistance
- **Tech savvy:** Low-medium (not very comfortable with tech)
- **Budget management:** Paper-based, relies on family for help
- **Pain point:** "My needs are complicated. I need help with personal care, work, and transportation. The budget consultant said these have to be separate. I'm confused."

**How they use the tool:**
1. Tool offers "simple" vs "advanced" mode (Leichte Sprache option)
2. Selects "advanced" mode to see all categories
3. Tool shows breakdown: personal care (SGB XI), work assistance (SGB IX), transportation
4. Tool explains: "You can combine these in ONE budget if you have permission"
5. Gets PDF with explanation of how to request combined budget
6. PDF includes Leichte Sprache version (simple language)

---

### Persona 4: Social Worker/Budget Consultant
- **Role:** Works at BAG UB or EUTB, helps 50+ people/year calculate budgets
- **Pain point:** Manual calculation is time-consuming; inconsistent across team members
- **Goal:** Use tool to standardize and speed up consultations
- **How they use the tool:**
  1. Opens tool, enters client info
  2. Gets calculation instantly (instead of 1–2 hours manual work)
  3. Prints PDF or shares with client
  4. Uses as teaching tool: "Look, here's the methodology"
  5. Can override/adjust if special circumstances exist
  6. Tool tracks all adjustments (audit trail for legal defense)

---

## Feature Specification

### Core Features (MVP)

#### Feature 1: Budget Calculation Wizard
**Purpose:** Step-by-step guide through budget calculation

**Screens:**
1. **Welcome & Overview**
   - Explain what budget is
   - Explain what they'll input
   - Explain what they'll get out
   - Estimate time: "3–5 minutes"

2. **Employment Information**
   - Monthly salary (gross or net?)
   - Type of work (office, manual, remote, mixed?)
   - Hours per week
   - Overtime (yes/no?)
   - Employer-provided benefits (health insurance, pension, etc.?)
   - Expected duration of employment (1 year, 5 years, permanent?)

3. **Disability & Support Needs**
   - Type of disability (select from list with examples)
   - Type of assistance needed (select multiple from list)
   - Hours per week needed
   - Intensity (low, medium, high? – affects wage)
   - Specific tasks (free text with examples)

4. **Assistant Profile**
   - Will you hire friend/family? (affects calculation)
   - Will assistant be full-time, part-time, or on-call?
   - Does assistant need training/certification?
   - Expected assistant salary expectations (if known)

5. **Regional Information**
   - Which Länder do you live in? (affects minimum wage, tax rules)
   - What's your Leistungsträger? (affects eligibility)

6. **Summary & Review**
   - System shows all inputs
   - User can go back and edit
   - Final step: "Generate my budget"

#### Feature 2: Automatic Calculation Engine
**Purpose:** Calculate budget based on inputs

**Calculation Components:**

A) **Base Hourly Rate**
```
Base Rate = Max(Minimum Wage, Previous Salary ÷ Hours Per Week ÷ 52 weeks)
Minimum Wage (Germany, 2026) = €13.90/hour
```

B) **Employer Social Contributions**
```
Contributions = Base Rate × 1.1965
(This includes: health 7.3%, pension 10.7%, unemployment 1.95%)
```

C) **Annual Hours**
```
Annual Hours = Hours Per Week × 52 - Vacation - Sick Leave
Vacation = Minimum 5 weeks (280 hours)
Sick Leave = Legal average 6 weeks (336 hours)
```

D) **Annual Salary Cost**
```
Annual Cost = Hourly Rate × Annual Hours × Contingency (110%)
Contingency = 10% buffer for unexpected costs
```

E) **Monthly Budget**
```
Monthly Budget = Annual Cost ÷ 12
```

F) **Confidence Ranges**
```
Low Estimate: Minimum wage only, 50% assistant utilization
Mid Estimate: Above calculation
High Estimate: Above calculation + training + contingency
```

#### Feature 3: Legal Justification Generator
**Purpose:** Create a document that proves the budget is legal

**Components:**
1. **Opening Statement**
   - "This budget is calculated in accordance with § 29 SGB IX"
   - "The following calculation methodology is based on..."

2. **Legal References**
   - § 29 SGB IX (right to personal budget)
   - § 33 SGB IX (personal assistance)
   - Relevant court decisions (Bundessozialgericht rulings)
   - BaR Guidelines (Handlungsempfehlungen der BAR)

3. **Detailed Calculation**
   - Shows every step
   - Explains each component
   - Cites minimum wage regulations
   - Cites tax law references

4. **Case Law Examples**
   - "Similar case: blind office worker, €20,500 budget approved"
   - Link to actual court decision (if public)
   - Shows how calculation aligns with precedent

5. **FAQ Section**
   - "What if I don't use all the budget?" → You can keep it in a reserve
   - "Can I save money if my assistant works part-time?" → Yes
   - "What if my salary changes?" → You can request budget adjustment
   - "What if Leistungsträger says this is too much?" → Here's what to do

#### Feature 4: Document Generation
**Purpose:** Create downloadable PDFs ready to submit

**Documents:**
1. **Budget Calculation Sheet** (PDF)
   - Formatted professionally
   - All calculations shown
   - Legal references footnoted
   - Shareable with consultant/Leistungsträger

2. **Covering Letter** (Word/PDF template)
   - "Dear [Leistungsträger]..."
   - References budget calculation sheet
   - Requests personal budget decision
   - Includes signature line

3. **Budget Management Guide** (PDF)
   - How to pay assistant (through what process?)
   - Tax obligations (must withhold income tax, pay social contributions)
   - Insurance requirements (employer liability, etc.)
   - Record-keeping (what documents to save?)
   - Budget review process (when does Leistungsträger review?)

4. **Simple Language Version** (Leichte Sprache)
   - Same information, simple vocabulary
   - Pictures/icons for key concepts
   - Shorter sentences
   - Glossary of terms

#### Feature 5: Sensitivity Analysis
**Purpose:** "What if" scenarios

**Questions the tool answers:**
- "What if I work only 30 hours/week instead of 40?"
- "What if I need 20 hours/week of help instead of 25?"
- "What if my salary is €20,000 instead of €15,000?"
- "What if minimum wage increases next year?"
- "What if I hire a friend (and don't pay taxes)?" ← NOT RECOMMENDED
- "What if I work part-time and can't afford full-time assistant?"

**Output:** Interactive slider showing how budget changes

#### Feature 6: Partner Network Integration
**Purpose:** Connect user to real consultants if needed

**Features:**
1. **"Find a consultant near me"**
   - Input Postal Code (PLZ)
   - Shows EUTB offices within 50km
   - Shows BAG UB consultants in region
   - Shows certified budget consultants

2. **"Schedule consultation"**
   - Calendar integration
   - Option to upload calculator results before consultation
   - Saves time (consultant doesn't start from zero)

3. **"Submit to Leistungsträger"**
   - System can send to local Integrationsamt
   - Tracks submission status
   - Sends reminder if no response in 30 days

---

### Advanced Features (Phase 2+)

#### Feature A: Mobile App
- Offline calculation (works without internet)
- Barcode scanning of salary slips
- Photo upload of employment contract

#### Feature B: Integration with myAbility.jobs
- After calculating budget, user is offered: "Now find a job!"
- Sends budget info to job application

#### Feature C: Employer Portal
- Employers can use tool to understand budget obligations
- "If I hire a blind person, what budget should I expect them to need?"
- Helps employer justify accessibility investments

#### Feature D: Multi-Language Support
- German (Deutsch)
- Simple Language (Leichte Sprache)
- English (for international users)
- Turkish (Türkçe) – large immigrant population
- Arabic (العربية)

#### Feature E: Budget Tracking
- Once budget is approved, users can track spending
- Monthly reporting to show how budget was used
- Alerts if spending exceeds or falls below budget

#### Feature F: Annual Review Assistant
- Reminder when budget review is due
- Auto-calculates if salary changed
- Suggests budget adjustment if needed

---

## Technical Requirements

### Technology Stack (Recommended)

**Frontend:**
- React.js or Vue.js (accessible, responsive)
- Tailwind CSS (accessibility-first CSS framework)
- Formik or React-Hook-Form (form state management)

**Backend:**
- Python (FastAPI or Django)
- Node.js (Express)
- Rust (Actix) – if performance-critical

**Database:**
- PostgreSQL (compliance with German data protection)
- Server in Germany (required for GDPR)

**PDF Generation:**
- PyPDF or ReportLab (Python)
- Puppeteer or wkhtmltopdf (Node.js)

**AI/NLP:**
- OpenAI GPT-4 API (or open-source LLM)
- For generating legal justification text

**Deployment:**
- Docker containers
- Kubernetes (if scaling)
- German cloud provider (AWS Frankfurt, Hetzner, Scaleway)

### Non-Functional Requirements

| Requirement | Specification |
|-------------|---------------|
| **Performance** | <2 sec calculation time, <1 sec page load |
| **Availability** | 99.5% uptime (allow 3.5 hours downtime/month) |
| **Scalability** | Support 10,000 concurrent users, 1M registered users |
| **Security** | End-to-end encryption, SSL/TLS, GDPR-compliant |
| **Data Storage** | Servers in Germany (GDPR), encrypted at rest |
| **Accessibility** | WCAG 2.1 AA, Leichte Sprache support |
| **Legal Compliance** | SGB IX compliant, BITV (German accessibility law) |
| **Offline Mode** | Core calculation works without internet |

---

## Legal Compliance

### SGB IX Compliance Checklist

**§ 29 SGB IX (Personal Budget):**
- ✅ Tool must reference correct legal section
- ✅ Calculation must comply with "Wunsch- und Wahlrecht" (freedom of choice)
- ✅ Calculation must not discriminate based on disability type

**§ 33 SGB IX (Personal Assistance):**
- ✅ Calculation must account for employer obligations
- ✅ Assistant must be treated as employee (not contractor)
- ✅ Minimum wage must be observed

**BaR Guidelines (Handlungsempfehlungen der Bundesarbeitsgemeinschaft für Rehabilitation):**
- ✅ Calculation should reference BaR methodology
- ✅ Tool should be tested against BaR examples

### Data Protection (GDPR)

**What data we collect:**
- Personal data: name, email, postal code, disability type
- Financial data: salary, employment details
- Generated documents: budget calculations, letters

**Data protection requirements:**
- ✅ Explicit consent before collecting data
- ✅ Encryption in transit (HTTPS)
- ✅ Encryption at rest (database)
- ✅ Right to delete data (users can request deletion)
- ✅ Right to data portability (users can export their data)
- ✅ No selling data to third parties

**Server location:**
- ✅ Must be in Germany (GDPR requirement for sensitive data)
- ✅ Recommended: Hetzner, Scaleway Berlin, or AWS Frankfurt

### Accessibility Requirements

**WCAG 2.1 AA:**
- ✅ Keyboard navigation
- ✅ Screen reader support
- ✅ High contrast text
- ✅ Alt text for images
- ✅ Captions for videos

**BITV (German Accessibility Law):**
- ✅ All public websites must comply
- ✅ Applies to government sites and those funded by government
- ✅ Annual audit recommended

**Leichte Sprache (Simple Language):**
- ✅ Short sentences (<10 words)
- ✅ Common vocabulary (avoid jargon)
- ✅ Present tense
- ✅ Active voice
- ✅ One idea per sentence
- ✅ Pictures for key concepts

---

## Implementation Roadmap

### Phase 1: MVP (Months 1–3, €80–100K)

**Sprint 1 (Weeks 1–2):**
- Project setup, team onboarding
- Design wireframes for wizard
- Database schema design

**Sprint 2 (Weeks 3–4):**
- Implement budget calculation engine
- Build form UI (employment + disability + support needs)
- Implement PDF generation (basic)

**Sprint 3 (Weeks 5–6):**
- Implement legal justification generator
- Build document download functionality
- Implement simple language mode

**Sprint 4 (Weeks 7–8):**
- Testing (unit, integration, user acceptance)
- Accessibility audit (WCAG 2.1 AA)
- Security audit

**Sprint 5 (Weeks 9–12):**
- Beta testing with 50 real users (EUTB/BAG UB)
- Iterate based on feedback
- Prepare for public launch

**MVP Features:**
- ✅ Budget calculation wizard
- ✅ Automatic calculation engine
- ✅ PDF generation
- ✅ Legal justification
- ✅ Simple language support

**MVP NOT including:**
- ❌ Mobile app
- ❌ Partner integrations
- ❌ Budget tracking
- ❌ AI-generated letters (manual templates only)

### Phase 2: Integration & Growth (Months 4–9, €80–150K)

**Features:**
- ✅ Integration with myAbility.jobs
- ✅ EUTB/BAG UB partner dashboard
- ✅ Employer portal
- ✅ Budget tracking for users
- ✅ AI-generated justification letters (OpenAI GPT integration)
- ✅ Multi-language support

### Phase 3: Advanced Features (Months 10–18, €100–200K)

**Features:**
- ✅ Mobile app (iOS + Android)
- ✅ Leistungsträger data integration (direct submission)
- ✅ Annual review automation
- ✅ Employer education portal
- ✅ Advanced analytics

---

## Success Metrics

**Usage Metrics:**
- 1,000 users in month 1
- 10,000 users in month 6
- 50,000 users in year 1
- 100,000+ users by year 3

**Financial Metrics:**
- Break-even by month 12
- €500K revenue by year 1
- €5M+ revenue by year 3

**Quality Metrics:**
- <2% calculation errors (audit by BAG UB)
- 95%+ WCAG compliance (accessibility audit)
- 4.5+ star rating on user reviews
- 90%+ approval rate by Leistungsträger (budgets approved within 2–3 months)

**Impact Metrics:**
- Average budget increase: +€3,000/month per user
- Time saved: 4–5 months per user
- User satisfaction: 4.5+/5 stars

---

## Next Steps

1. **Validate the Problem** – Survey 50 personal budget users, ask if they'd use this tool
2. **Partner with EUTB/BAG UB** – Get their feedback on calculation methodology
3. **Prototype MVP** – Build quick prototype to test with real users
4. **Secure Funding** – Apply for BMAS grants or angel investment
5. **Build MVP** – Full development of Phase 1
6. **Beta Test** – Test with 50–100 real users
7. **Public Launch** – Go live with marketing
8. **Measure Impact** – Track metrics, iterate

---

**Document Version:** 1.0  
**Last Updated:** December 2026  
**Status:** Ready for Development

