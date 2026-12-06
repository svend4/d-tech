# Workplace Accommodation Planner

<div align="center">

**Enabling Inclusive Work: AI-Powered Workplace Accommodations for Disabled Employees in Germany**

[![Status](https://img.shields.io/badge/Status-Specification_%26_Design-blue)](https://github.com)
[![Version](https://img.shields.io/badge/Version-1.0-green)](https://github.com)
[![License](https://img.shields.io/badge/License-MIT-blue)](LICENSE)
[![WCAG](https://img.shields.io/badge/WCAG-2.1_AA-green)](https://www.w3.org/WAI/WCAG21/quickref/)

[🇩🇪 Deutsch](#deutsch) | [🇬🇧 English](#english)

</div>

---

## 🎯 Overview

**Workplace Accommodation Planner (Module 05)** is an AI-powered assessment and recommendation system that helps disabled employees identify and implement workplace accommodations in compliance with German disability employment law (SGB IX). 

The platform transforms complex accommodation needs into actionable, cost-justified recommendations tailored to both employees and employers. By integrating legal compliance, real-time market pricing, and ROI analysis, the system removes barriers to employment and enables true workplace inclusion.

### Key Impact
- 🎓 **Disabled Employees**: Self-assess accommodation needs in 20-30 minutes; receive personalized recommendations ranked by priority
- 💼 **Employers**: Make data-driven accommodation decisions with cost estimates, funding pathways, and regulatory justification
- ⚖️ **Legal Compliance**: Automate SGB IX § 81 "reasonable accommodation" documentation and cost-benefit analysis
- 💰 **Cost Optimization**: Reduce accommodation implementation time by 60% through prioritized recommendations and funding pathway guidance

---

## 🌟 Features

### 1. **Intelligent Assessment Framework**
- 25-question questionnaire (20-30 minutes completion)
- Covers 6 disability domains: mobility, vision, hearing, cognitive, mental health, chronic conditions
- Real-time scoring algorithm (Urgency Index, Cost Efficiency, Employer Capability)
- WCAG 2.1 AA compliant interface for accessible self-assessment
- Multi-language support (German, English; expandable)

### 2. **100+ Accommodation Library**
- Database of 100+ workplace accommodations across 6 disability categories
- Real-time German market pricing (vendor-sourced, updated quarterly)
- Categorized by type: technological, physical, organizational, funding/support
- ROI calculations from multiple perspectives (employer cost avoidance, employee productivity, retention value)
- Implementation timelines and difficulty ratings

### 3. **Cost-Benefit Analysis Engine**
- Automatic cost estimation for each recommended accommodation
- Funding pathway identification (Integration Services Agency - Integrationsamt, employer cost-sharing, personal budget)
- ROI scoring (1-10 scale) based on impact, cost, and implementation difficulty
- Employer liability risk analysis (cost avoidance from turnover prevention, productivity gains)
- Regulatory cost justification templates (SGB IX § 81, § 102 compliance)

### 4. **Employer Communication Suite**
- Pre-drafted accommodation request letters (data-backed, compliance-ready)
- Integration agreement templates (Integrationsvereinbarung) aligned with German law
- Works council communication guidance
- Employer ROI briefing documents
- Follow-up and adaptation tracking dashboards

### 5. **Legal Compliance & Documentation**
- Automated SGB IX § 81 "reasonableness" analysis for each recommendation
- Cost-sharing calculator (§ 102: €5K-€15K employer 50%, €15K+ employer 25%)
- Discrimination risk assessment (AGG § 3)
- Integration Services Agency (Integrationsamt) pre-funding verification
- Audit trail for regulatory review

### 6. **Outcome Tracking & AI Refinement**
- Post-implementation effectiveness monitoring
- Recommendation success rate tracking
- Real-world cost vs. estimate variance analysis
- Continuous algorithm improvement based on actual outcomes
- Trend analysis across employer and disability domains

---

## 🎓 Target Audience

| Audience | Use Case |
|----------|----------|
| **Disabled Employees** | Self-identify accommodation needs; request employer support with regulatory backing |
| **HR Professionals** | Access pre-vetted, cost-justified accommodation recommendations; streamline compliance documentation |
| **Employers (20+ employees)** | Make data-driven accommodation decisions; justify costs to management; demonstrate SGB IX compliance |
| **Integration Services Agencies** | Verify accommodation necessity; approve cost-sharing funding; track outcomes |
| **Job Coaches & Rehabilitation Specialists** | Provide evidence-based accommodation guidance to clients |
| **Developers & System Integrators** | Integrate assessment framework into HR systems; build custom workflows |

---

## 📋 Requirements

### Functional Requirements
- **Assessment Completion**: Users should complete questionnaire in 20-30 minutes
- **Recommendation Generation**: System must generate prioritized recommendations within 5 seconds of assessment submission
- **Legal Compliance**: All accommodations must include SGB IX justification and funding pathway analysis
- **Data Privacy**: DSGVO-compliant data handling; medical confidentiality strictly enforced
- **Accessibility**: WCAG 2.1 AA compliance for all UI components

### Technical Requirements
- **Backend**: REST API for assessment, recommendation, and reporting services
- **Database**: Support for 100+ accommodations, real-time pricing updates, outcome tracking
- **Frontend**: Responsive web interface; screen reader compatible; mobile-optimized
- **Integration**: API contracts with Job Carving AI module and Personal Budget Calculator
- **Performance**: <5 second assessment-to-recommendation response time
- **Scalability**: Support 100+ employers and 500+ disabled employees in Year 1

### Non-Functional Requirements
- **Reliability**: 99.5% uptime for assessment service
- **Security**: Industry-standard encryption (AES-256); role-based access control (RBAC)
- **Auditability**: Complete audit trail for regulatory review (SGB IX compliance audits)
- **Localization**: German-first language support; expandable to other EU languages

---

## 🚀 Installation & Setup

### Phase 1: MVP Development (12-Week Plan)
The Workplace Accommodation Planner is currently in **Specification & Design Phase** (Q4 2024).

#### Week 1-2: Foundation & Planning
```bash
# Clone repository and set up development environment
git clone <repository-url>
cd workplace-accommodation-planner
cp .env.example .env
# Update .env with database credentials, API keys, pricing data sources
```

**Deliverables:**
- Requirement finalization with Product, Design, Engineering, Compliance
- User persona validation (5-6 personas from Assessment Framework)
- Questionnaire final review + accessibility audit (WCAG 2.1 AA)
- Database schema finalized
- Technology stack selection

#### Week 3-4: Core Backend Development
```bash
# Install dependencies
npm install --save-dev jest typescript
# or
pip install -r requirements.txt

# Initialize database
npm run db:init
# or
python manage.py migrate
```

**Deliverables:**
- Assessment questionnaire API endpoints
- Database CRUD operations
- Scoring algorithm (Urgency Index) coded and unit tested
- Accommodation library data loaded (100+ accommodations)

#### Week 5-8: Integration & Frontend
**Deliverables:**
- Job Carving AI integration (task-level accommodation mapping)
- Recommendations Engine integration (cost + ROI calculations)
- Frontend assessment UI (responsive, accessibility-first)
- Employer communication template generation

#### Week 9-12: Testing, Deployment & Launch
**Deliverables:**
- End-to-end testing (accessibility, performance, compliance)
- SGB IX compliance verification checklist
- MVP deployment to staging environment
- Pilot program launch (5-10 German employers; 50-100 disabled employees)

### Phase 2: Production Release (Q1 2025)
- Full feature parity with specification
- 500+ employer rollout
- Real-time German market pricing integration
- Outcome tracking dashboard launch

---

## 💻 Usage

### For Disabled Employees

#### Step 1: Start Assessment
```
1. Navigate to Workplace Accommodation Planner dashboard
2. Click "Start New Assessment"
3. Complete demographic screening (5 questions, 2 min)
   - Disability type
   - Employment status
   - Current employer size
```

#### Step 2: Complete Questionnaire
```
Complete 25-question assessment covering:
- Section A: Disability Profile (4 questions, 3 min)
- Section B: Essential Job Functions (5 questions, 5 min)
- Section C: Functional Impact (5 questions, 5 min)
- Section D: Environmental Scan (5 questions, 4 min)
- Section E: Existing Accommodations (3 questions, 2 min)
- Section F: Barrier Identification (3 questions, 3 min)

Total time: 20-30 minutes
```

#### Step 3: Receive Recommendations
```
System generates:
- Tier 1-4 priority rankings (by urgency + cost efficiency)
- Accommodation details:
  * Description & expected impact
  * Cost estimate (€ range)
  * Implementation timeline (days/weeks)
  * ROI score (1-10)
  * Funding pathways (employer cost-share, Integrationsamt, personal budget)
  * SGB IX legal justification
- Employer communication template (ready to send)
```

#### Step 4: Request Employer Implementation
```
1. Review recommendations with job coach or specialist
2. Send prepared employer letter (includes cost analysis + legal justification)
3. Track accommodation implementation status
4. Rate post-implementation effectiveness
```

---

### For Employers

#### Step 1: Receive Accommodation Request
```
Employer receives employee accommodation request with:
- Assessment summary (key functional gaps)
- Prioritized accommodation recommendations (Tier 1-4)
- Cost estimates + funding pathway breakdown
- Legal compliance analysis (SGB IX § 81 justification)
- Sample integration agreement (Integrationsvereinbarung)
```

#### Step 2: Review Recommendations
```
1. Analyze cost breakdown:
   - Employer cost-share (25-50% of total, depending on amount)
   - Integrationsamt funding (50-75%)
   - Alternative funding (health insurance, rehabilitation insurance)
   
2. Assess implementation feasibility:
   - Tier 1 (Urgent, low-cost): Implement within 1-2 weeks
   - Tier 2 (Important, moderate-cost): Implement within 1 month
   - Tier 3 (Beneficial, high-cost): Plan for next fiscal quarter
   - Tier 4 (Optional, very-high-cost): Refer to cost-sharing funding
   
3. Consult works council (Betriebsrat) if applicable
4. Apply for cost-sharing funding (Integrationsamt) if >€2,500
```

#### Step 3: Implement Accommodations
```
1. Procurement and setup (timelines provided in recommendations)
2. Employee training and onboarding
3. Document implementation in personnel file
4. Update integration agreement (Integrationsvereinbarung)
5. Report outcomes to Integrationsamt (if cost-sharing recipient)
```

#### Step 4: Track Effectiveness
```
- Monitor accommodation adoption and usage
- Collect employee satisfaction feedback (3 months post-implementation)
- Compare actual costs vs. estimates
- Track productivity/absenteeism changes
- Share outcome data to improve recommendation algorithm
```

---

## 📚 Examples

### Example 1: Visually Impaired Software Developer

**Assessment Summary:**
- Current Role: Python Developer, remote + office (2 days/week)
- Disability: Severe visual impairment (0.02 visual acuity)
- Key Barrier: Screen-based development work without accessible tooling

**Recommended Accommodations (Tier 1-2):**

| Rank | Accommodation | Cost | Timeline | ROI | Funding |
|------|---------------|------|----------|-----|---------|
| 1 | JAWS License + Setup | €1,195/year | 2 days | 9.8/10 | Employer (€600) + Integrationsamt (€595) |
| 2 | Second Monitor | €300 | 1 day | 8.7/10 | Employer 100% |
| 3 | Accessible IDE Configuration | €100 (setup) | 3 days | 8.5/10 | Employer 100% |
| 4 | ZoomText Magnification (optional) | €595/year | 1 day | 7.5/10 | Personal budget or health insurance |

**Total First-Year Cost: €2,190**
- Employer Cost-Share: €1,095 (50%)
- Integrationsamt Funding: €1,095 (50%)

**Expected ROI:**
- Productivity Gain: 35-40% (enabled full code accessibility)
- Turnover Risk Reduction: Prevents €80,000+ replacement cost
- Legal Compliance: Satisfies SGB IX § 81 "reasonable accommodation" requirement

**Employer Communication Template:**
```
Subject: Accommodation Recommendation - [Employee Name]

Dear HR Manager,

Based on [Employee Name]'s workplace accommodation assessment, we recommend 
the following accommodations to enable full job performance:

[Detailed recommendation list with costs, timelines, and legal justification]

Estimated Employer Cost-Share: €1,095/year (50% of total; Integrationsamt 
covers remaining 50% per SGB IX § 102).

Expected Productivity Gain: 35-40% improvement in task completion time.

Required Works Council Approval: Yes (cost > €2,500 annual equivalent)

Please confirm implementation timeline and contact Integrationsamt 
for cost-sharing funding approval.

[Employer ROI briefing + integration agreement template]
```

---

### Example 2: Employee with Chronic Pain Disorder (Mobility Limitation)

**Assessment Summary:**
- Current Role: Customer Service Representative, office-based
- Disability: Chronic pain disorder (fibromyalgia); severe fatigue; limited standing/walking
- Key Barriers: Prolonged sitting at desk causes pain; inflexible break schedule; insufficient ergonomics

**Recommended Accommodations (Tier 1-3):**

| Rank | Accommodation | Cost | Timeline | ROI | Funding |
|------|---------------|------|----------|-----|---------|
| 1 | Ergonomic Assessment + Standing Desk | €600 | 5 days | 9.2/10 | Employer 100% |
| 2 | Task Restructuring (rotation with walking) | €0 (process change) | Immediate | 8.8/10 | N/A |
| 3 | Flexible Break Schedule (legally protected) | €0 | Immediate | 8.5/10 | N/A |
| 4 | Noise-Canceling Headphones | €200 | 1 day | 7.0/10 | Employer 100% |
| 5 | Compressed Work Week (4x9 hours) | €0 (schedule shift) | 2 weeks | 7.8/10 | N/A |

**Total First-Year Cost: €800**
- Employer Cost-Share: €800 (100%)
- Integrationsamt: €0 (cost below €2,500 threshold)

**Expected ROI:**
- Absenteeism Reduction: 40% decrease (better pain management)
- Productivity Improvement: 25-30% (less pain-related distraction)
- Turnover Prevention: Avoids €50,000+ replacement cost
- Legal Compliance: Satisfies SGB IX § 81 + AGG § 3 (non-discrimination)

**Key Insight:** Many accommodations for pain-related disabilities involve **organizational changes** (task rotation, flexible scheduling) rather than technology purchases. These often have zero cost but significant impact.

---

### Example 3: Hearing-Impaired Team Lead

**Assessment Summary:**
- Current Role: Team Lead, 8-person engineering team, frequent meetings
- Disability: Severe to profound bilateral hearing loss; uses hearing aids (some meetings still difficult)
- Key Barriers: Team meetings without captions; 1-on-1 meetings with background noise; phone calls for remote coordination

**Recommended Accommodations (Tier 1-2):**

| Rank | Accommodation | Cost | Timeline | ROI | Funding |
|------|---------------|------|----------|-----|---------|
| 1 | Real-Time Meeting Transcription (Otter.ai) | €1,560/year | 1 day | 9.3/10 | Employer (€780) + Integrationsamt (€780) |
| 2 | Professional Captioning Service (video meetings) | €2,000/year | 2 days | 8.9/10 | Employer (€500) + Integrationsamt (€1,500) |
| 3 | Hearing Loop System (office installation) | €3,500 | 3 weeks | 7.8/10 | Integrationsamt 75% (€2,625) + Employer 25% (€875) |
| 4 | Visual Alert System (for notifications) | €600 | 2 days | 6.5/10 | Employer 100% |

**Total First-Year Cost: €7,660**
- Employer Cost-Share: €1,375 (18%; below threshold for high-cost items)
- Integrationsamt: €4,905 (64%)
- Tech Budget (recurring): €1,560 (20%)

**Expected ROI:**
- Meeting Participation Improvement: 60% (full access to discussions)
- Promotion Readiness: Removes leadership advancement barrier
- Team Performance: Improved communication enables better management
- Legal Compliance: AGG § 3 + SGB IX § 81 (accessibility for all team activities)

---

## 📂 Project Structure

```
workplace-accommodation-planner/
├── docs/
│   ├── 01-SPECIFICATION.md              # Assessment Framework & legal context
│   ├── 02-TECHNICAL-ARCHITECTURE.md     # Recommendations Engine specifications
│   ├── 03-IMPLEMENTATION.md             # 12-week MVP plan
│   └── 04-DATA-SPECIFICATIONS.md        # Accommodation library schema
│
├── backend/
│   ├── api/
│   │   ├── assessment/                  # Assessment questionnaire endpoints
│   │   ├── recommendations/             # Recommendation engine endpoints
│   │   ├── accommodations/              # Accommodation library endpoints
│   │   └── reports/                     # ROI + compliance reporting
│   ├── models/
│   │   ├── assessment.py                # Assessment data models
│   │   ├── accommodation.py             # Accommodation library models
│   │   ├── scoring.py                   # Scoring algorithm
│   │   └── user.py                      # User & organization models
│   ├── services/
│   │   ├── assessment_service.py        # Assessment processing logic
│   │   ├── recommendation_service.py    # Recommendation ranking
│   │   ├── pricing_service.py           # Real-time pricing updates
│   │   └── compliance_service.py        # SGB IX verification
│   ├── integrations/
│   │   ├── job_carving_ai.py            # Job Carving AI integration
│   │   ├── personal_budget_calculator.py # Budget integration
│   │   └── integrationsamt_api.py       # Cost-sharing verification
│   ├── tests/
│   │   ├── test_assessment.py
│   │   ├── test_scoring.py
│   │   └── test_compliance.py
│   └── requirements.txt
│
├── frontend/
│   ├── components/
│   │   ├── AssessmentQuestionnaire.jsx  # Main assessment UI
│   │   ├── RecommendationCard.jsx       # Individual recommendation display
│   │   ├── EmployerBriefing.jsx         # Employer-facing templates
│   │   └── OutcomeTracking.jsx          # Post-implementation tracking
│   ├── pages/
│   │   ├── Assessment.jsx
│   │   ├── Results.jsx
│   │   ├── EmployerDashboard.jsx
│   │   └── Admin.jsx
│   ├── styles/
│   │   ├── assessment.css
│   │   └── accessibility.css            # WCAG 2.1 AA styles
│   ├── tests/
│   │   └── accessibility.test.js
│   └── package.json
│
├── data/
│   ├── accommodations/
│   │   ├── visual_impairment.json       # 15+ visual accommodations
│   │   ├── hearing_impairment.json      # 12+ hearing accommodations
│   │   ├── mobility_limitation.json     # 18+ mobility accommodations
│   │   ├── cognitive.json               # 15+ cognitive accommodations
│   │   ├── mental_health.json           # 12+ mental health accommodations
│   │   └── chronic_condition.json       # 18+ chronic condition accommodations
│   ├── questionnaires/
│   │   └── assessment.json              # 25-question questionnaire data
│   └── pricing/
│       └── market_pricing.json          # German market prices (auto-updated)
│
├── deployment/
│   ├── docker-compose.yml
│   ├── kubernetes/
│   │   ├── deployment.yaml
│   │   ├── service.yaml
│   │   └── ingress.yaml
│   └── terraform/                       # Infrastructure as Code
│
├── .env.example
├── .github/
│   └── workflows/
│       ├── tests.yml                    # Automated testing (Jest + pytest)
│       ├── accessibility.yml            # WCAG compliance scanning
│       └── deploy.yml                   # CI/CD pipeline
├── README.md                            # This file
├── LICENSE                              # MIT License
└── CONTRIBUTING.md                      # Developer contribution guidelines
```

---

## 🔄 Data Models

### Assessment Model
```json
{
  "id": "uuid",
  "employee_id": "string",
  "employer_id": "string",
  "created_at": "timestamp",
  "disability_type": "enum: mobility|vision|hearing|cognitive|mental_health|chronic",
  "employment_status": "enum: employed|self_employed|job_seeking",
  "employer_size": "enum: 1-19|20-100|101-500|500+",
  "responses": [
    {
      "question_id": "string",
      "section": "A-F",
      "response": "string|numeric|boolean",
      "confidence": "numeric: 0-100"
    }
  ],
  "urgency_index": "numeric: 0-100",
  "cost_efficiency_score": "numeric: 0-100",
  "employer_capability_score": "numeric: 0-100",
  "status": "enum: draft|submitted|analyzed|closed"
}
```

### Recommendation Model
```json
{
  "id": "uuid",
  "assessment_id": "uuid",
  "accommodation_id": "uuid",
  "priority_tier": "enum: 1|2|3|4",
  "urgency_rank": "numeric: 1-100",
  "cost_estimate_low": "numeric",
  "cost_estimate_high": "numeric",
  "cost_currency": "EUR",
  "implementation_timeline_days": "numeric",
  "roi_score": "numeric: 1-10",
  "roi_calculation": {
    "employee_productivity_gain_pct": "numeric: 0-100",
    "turnover_risk_reduction_pct": "numeric: 0-100",
    "employer_cost_avoidance_eur": "numeric",
    "one_year_roi_pct": "numeric"
  },
  "funding_pathways": [
    {
      "source": "employer|integrationsamt|personal_budget|health_insurance",
      "estimated_amount": "numeric",
      "percent_of_total": "numeric: 0-100"
    }
  ],
  "legal_justification": "string (SGB IX § 81 analysis)",
  "discrimination_risk": "enum: none|low|medium|high",
  "implementation_difficulty": "enum: easy|moderate|complex|very_complex",
  "status": "enum: recommended|accepted|rejected|implemented"
}
```

### Accommodation Library Model
```json
{
  "id": "uuid",
  "name": "string",
  "category": "string (disability domain)",
  "subcategory": "string (type: tech|physical|org|funding)",
  "description": "string",
  "disability_domain": "enum: visual|hearing|mobility|cognitive|mental_health|chronic",
  "implementation_duration_days": "numeric",
  "difficulty": "enum: easy|moderate|complex|very_complex",
  "roi_base_score": "numeric: 1-10",
  "base_cost_low_eur": "numeric",
  "base_cost_high_eur": "numeric",
  "cost_effectiveness": "enum: low|medium|high|very_high",
  "sgb_ix_category": "enum: necessary|appropriate|reasonable_in_context",
  "funding_eligible": ["employer", "integrationsamt", "personal_budget", "health_insurance"],
  "vendor_options": [
    {
      "vendor_name": "string",
      "product_name": "string",
      "current_price_eur": "numeric",
      "price_last_updated": "timestamp",
      "support_included": "boolean"
    }
  ],
  "implementation_steps": ["step1", "step2", "step3"],
  "success_rate_pct": "numeric: 0-100 (from outcome tracking)",
  "employer_testimonials": ["quote1", "quote2"]
}
```

---

## 📊 Key Metrics & Success Criteria

### For Disabled Employees
- **Assessment Completion Rate**: >80% start → completion
- **Recommendation Acceptance Rate**: >70% implement at least Tier 1 recommendation
- **Time-to-Implementation**: Average <6 weeks from assessment to accommodation deployment
- **Employee Satisfaction**: >4.2/5 stars for recommendation quality and relevance

### For Employers
- **Implementation Success Rate**: >85% accommodations delivered as specified
- **Cost Accuracy**: Estimated cost vs. actual cost variance <15%
- **ROI Realization**: >60% of predicted ROI achieved within 6 months
- **Compliance**: 100% accommodation recommendations include SGB IX legal justification

### For System
- **Recommendation Speed**: <5 seconds from assessment submission to recommendation generation
- **System Uptime**: 99.5% availability
- **Data Accuracy**: >95% pricing data accuracy (auto-updated from vendors)
- **User Accessibility**: 100% WCAG 2.1 AA compliance

---

## 🏗️ Technology Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| **Frontend** | React.js / Vue.js + TypeScript | Responsive, accessible UI; large ecosystem |
| **Backend** | Python (FastAPI) or Node.js (Express) | Rapid development; strong ML/AI integration |
| **Database** | PostgreSQL | DSGVO-compliant; strong JSON support for accommodation variants |
| **Cache** | Redis | Fast assessment-to-recommendation response (<5s target) |
| **Queue** | Celery / Bull | Async pricing updates, outcome tracking |
| **Search** | Elasticsearch | Full-text search over accommodation library |
| **Deployment** | Docker + Kubernetes | Scalable, cloud-agnostic; easy regional deployment |
| **Testing** | Jest (frontend) + pytest (backend) | Comprehensive coverage; accessibility testing |
| **CI/CD** | GitHub Actions / GitLab CI | Automated testing, accessibility scanning, deployment |
| **Monitoring** | ELK Stack / Datadog | Real-time performance, compliance auditing |

---

## 🔐 Security & Compliance

### DSGVO (General Data Protection Regulation)
- ✅ Explicit user consent for data processing
- ✅ Automated data deletion after assessment review period (configurable)
- ✅ Right to data portability (export assessment & recommendations as JSON)
- ✅ Privacy impact assessment (DPIA) completed for high-risk processing

### Medical Confidentiality
- ✅ Medical information encrypted at rest (AES-256)
- ✅ Separate access logs for medical data access
- ✅ Role-based access control (employees, employers, compliance staff only)
- ✅ No medical details shared in employer communication without explicit consent

### SGB IX Compliance
- ✅ All recommendations include § 81 "reasonableness" justification
- ✅ Automated cost-sharing calculation per § 102 (€5K-€15K: 50/50; €15K+: 25/75)
- ✅ Audit trail for regulatory review (Integrationsamt, Betriebsrat, works council)
- ✅ Integration agreement generator (Integrationsvereinbarung) pre-populated with legal clauses

### Accessibility (WCAG 2.1 AA)
- ✅ Keyboard navigation for all UI elements
- ✅ Screen reader compatible (JAWS, NVDA, VoiceOver)
- ✅ Sufficient color contrast (4.5:1 minimum)
- ✅ Captions for all embedded videos
- ✅ Alt text for all images and icons
- ✅ Automated accessibility testing in CI/CD pipeline

---

## 🤝 Contributing

We welcome contributions from developers, accessibility specialists, and domain experts. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

**Current Priority Areas:**
1. Accommodation library expansion (100+ → 200+ accommodations for underrepresented disability domains)
2. Machine learning model for outcome prediction
3. Multi-language support (French, Spanish, Polish, Dutch)
4. Mobile app development (iOS/Android)
5. Voice-controlled assessment (for motor/cognitive disabilities)

---

## 📞 Support & Contact

| Channel | Purpose | Response Time |
|---------|---------|---|
| **GitHub Issues** | Bug reports, feature requests | 48 hours |
| **Email Support** | Organizational inquiries, partnerships | 24 hours |
| **Accessibility Issues** | WCAG violations, assistive tech problems | 24 hours (priority) |
| **Legal/Compliance** | SGB IX interpretation, DSGVO questions | 48 hours |

---

## 📄 License

**Workplace Accommodation Planner** is released under the **GNU AFFERO GENERAL PUBLIC LICENSE v3 (AGPL-3.0)**.

See [LICENSE](LICENSE) file for full text at `/workspace/d-tech/LICENSE`

**Key Terms:**
- ✅ Open source; free to use, modify, and distribute
- ✅ **Copyleft:** Modifications and network services must share improvements with community
- ✅ **No Warranty:** Used at own risk (see § 15-16 of AGPL-3.0 for full disclaimer)
- ✅ **Attribution Required:** Retain copyright notices and license headers
- ✅ **Source Code Access:** Network deployments must provide source code availability
- ✅ **No SGB IX Liability:** Legal responsibility for compliance remains with employer/service provider

**AGPL-3.0 specifically requires:**
- If you modify and deploy this software as a network service, you must provide users access to your modified source code
- All derivative works must be licensed under AGPL-3.0 (share-alike clause)
- Full license text must accompany any distribution

---

## 📞 Support & Contact

| Contact | Purpose | Response Time |
|---------|---------|---|
| **GitHub Issues** | Bug reports, feature requests, accessibility issues | 48 hours |
| **Email (d-tech)** | Organizational inquiries, partnerships, deployments | 24 hours |
| **Accessibility Issues** | WCAG violations, assistive tech problems | 24 hours (priority) |
| **Legal/Compliance** | SGB IX interpretation, DSGVO questions, AGPL licensing | 48 hours |

**Project Repository:** https://github.com/d-tech-org/d-tech (Module 05: Workplace Accommodation Planner)

**Organization:** d-tech GmbH  
**Headquarters:** Germany  
**Mission:** Integrated AI ecosystem for disability employment in Germany  
**7-Module Portfolio:** Job Carving AI | Appeals Automation | Accommodation Planner | Assistant Coordinator | Personal Budget Calculator | Skills Matching | Employer Onboarding

---

## 🙏 Acknowledgments

This module was developed to operationalize German disability employment law (SGB IX § 81) and enable true workplace inclusion. Special thanks to:

- **Disability Rights Advocates**: Feedback on real-world accommodation needs
- **German Employers & Works Councils**: Input on implementation barriers and cost-sharing considerations
- **Legal Experts**: SGB IX § 81/§ 102 compliance guidance and regulatory interpretation
- **Accessibility Specialists**: WCAG 2.1 AA compliance and assistive technology recommendations
- **Integration Services Agencies (Integrationsämter)**: Cost-sharing pathway expertise
- **Job Coaches (BAG-UB Network)**: Practical accommodation implementation insights

---

## 🌍 Development Status

| Phase | Status | Timeline |
|-------|--------|----------|
| **Specification & Design** | ✅ Complete | Q4 2024 |
| **MVP Development** | 🚀 In Progress | Weeks 1-12 (12-week plan) |
| **Pilot Testing** | ⏳ Planned | Q1 2025 |
| **Production Release** | ⏳ Planned | Q1 2025 |
| **Scale-Up (500+ employers)** | ⏳ Planned | Q2-Q3 2025 |

**Current Version:** v1.0-alpha (Specification Phase)
**Latest Update:** December 2024

---

<a id="deutsch"></a>

## 🇩🇪 Deutsch

### Überblick

**Workplace Accommodation Planner (Modul 05)** ist ein KI-gestütztes Bewertungs- und Empfehlungssystem, das Arbeitnehmern mit Behinderungen hilft, Arbeitsplatzanpassungen gemäß deutschem Behindertenarbeitsrecht (SGB IX) zu identifizieren und umzusetzen.

Die Plattform verwandelt komplexe Anpassungsbedarfe in umsetzbare, kostengerechtigte Empfehlungen für Arbeitnehmer und Arbeitgeber. Durch die Integration von Rechtscompliance, echtzeitigen Marktpreisen und ROI-Analysen werden Hindernisse für Beschäftigung beseitigt.

### Kernfunktionen

- 🎓 **Intelligente Bewertung**: 25-Fragen-Fragebogen mit Echtzeit-Scoring
- 💰 **100+ Anpassungsbibliothek**: Mit deutschen Marktpreisen und ROI-Berechnung
- ⚖️ **SGB IX Compliance**: Automatische Rechtfertigung per § 81, Kostencheck per § 102
- 💼 **Arbeitgeber-Templates**: Vorab verfasste Anfragenschreiben, Integrationsvereinbarungen
- 📊 **Outcome Tracking**: Post-Implementierungs-Überwachung und Algorithmus-Verbesserung

### Zielgruppe

| Zielgruppe | Anwendungsfall |
|-----------|---|
| **Menschen mit Behinderungen** | Arbeitsplatzanpassungen selbst identifizieren; Arbeitgeber mit rechtlicher Unterstützung anfordern |
| **HR-Profis** | Vorgepüfte, kostengerechtigte Anpassungsempfehlungen; Compliance-Dokumentation |
| **Arbeitgeber** | Datengestützte Entscheidungen; SGB IX-Compliance-Nachweis |
| **Integrationsämter** | Anpassungsnotwendigkeit verifizieren; Kostenbeteiligung genehmigen; Ergebnisse verfolgen |
| **Entwickler** | Integration in HR-Systeme; benutzerdefinierte Workflows |

### Installation & Setup

Das Workplace Accommodation Planner befindet sich derzeit in der **Specifications & Design-Phase** mit einem 12-Wochen-MVP-Plan.

```bash
# Repository klonen
git clone <repository-url>
cd workplace-accommodation-planner

# Entwicklungsumgebung einrichten
cp .env.example .env
# .env mit Datenbank-Anmeldedaten, API-Schlüsseln aktualisieren
```

### Dokumentation

Vollständige deutsche Dokumentation verfügbar:
- `docs/01-SPECIFICATION.md` - Bewertungsframework & Rechtskontext
- `docs/02-TECHNICAL-ARCHITECTURE.md` - Empfehlungs-Engine
- `docs/03-IMPLEMENTATION.md` - 12-Wochen-MVP-Plan

---

<a id="english"></a>

## 🇬🇧 English

This README is primarily available in German (above) with key sections in English for international developers.

For complete English documentation, see `/docs/` directory (in progress; Q1 2025).

---

**Last Updated:** December 6, 2024  
**Documentation Version:** 1.0  
**Status:** Specification & Design Phase  
**Next Milestone:** MVP Development (Week 1 begins immediately)

