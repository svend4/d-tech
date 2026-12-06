# Build Costs: d-tech Platform Development Budget
**12-Week Implementation Plan | €330K Total | German Labor Market Data**

---

## Executive Summary

The d-tech platform requires a **12-week development sprint** to build Modules 4-5 (Accommodation Planner and advanced ecosystem features) with a total budget of **€330,000**. This includes a core 9-FTE team, cloud infrastructure, third-party services, and contingency reserves. The build timeline assumes Modules 1-3 are operational (pre-seed phase) and focuses on scaling to production-grade, investor-ready infrastructure.

**Budget Breakdown:**
- Personnel (9 FTE, 12 weeks): €202,000
- Infrastructure & Technology: €65,000
- Third-Party Services & Integration: €32,000
- Tools, Licenses & Contingency: €31,000
- **Total Build Cost: €330,000**

---

## Organizational Structure & Personnel Costs

### Team Composition (12-Week Build Phase)

**Core Development Team (9 FTE):**

| Role | Headcount | Annual Salary (Brutto) | Employer Tax Rate | 12-Week Cost |
|------|-----------|----------------------|-------------------|-------------|
| Product Manager | 1 | €80,000 | 20% | €7,692 |
| Backend Engineer | 2 | €75,000 | 20% | €14,423 |
| Frontend Engineer | 2 | €70,000 | 20% | €13,462 |
| QA/Test Engineer | 1 | €60,000 | 20% | €5,769 |
| DevOps/Infrastructure | 1 | €65,000 | 20% | €6,250 |
| Compliance Officer | 1 | €70,000 | 20% | €6,731 |
| Operations Manager | 1 | €55,000 | 20% | €5,288 |
| **TOTAL PERSONNEL COST** | **9** | - | - | **€59,615** |

**Extended Team (Partial Allocation - 12 weeks):**

| Role | Hours/Week | Rate | 12-Week Cost |
|------|-----------|------|-------------|
| Security Consultant | 10 hrs | €150/hr | €18,000 |
| Data Protection (DPO) | 8 hrs | €140/hr | €13,440 |
| Legal Review (External) | 20 hrs | €200/hr | €48,000 |
| Product Design Lead | 20 hrs | €120/hr | €28,800 |
| **EXTENDED TEAM TOTAL** | - | - | **€108,240** |

**Combined Personnel Cost (Core + Extended): €167,855**

### German Payroll & Tax Calculations

**Employer Social Insurance (Arbeitgeberanteil):**
- Health insurance (Krankenversicherung): 7.3%
- Pension (Rentenversicherung): 9.3%
- Unemployment (Arbeitslosenversicherung): 1.2%
- Accident insurance (Berufsgenossenschaft): 1.5-2.0% (varies by industry)
- **Total social contribution: ~20% of gross salary**

**Example: Backend Engineer Calculation**
- Annual gross salary: €75,000
- Monthly gross: €6,250
- Monthly employer contribution (20%): €1,250
- 12-week cost: €6,250 × 3 months + €1,250 × 3 months employer = €22,500 gross cost
- Divided across 2 engineers: €11,250 per engineer, €22,500 total for backend team

**German Tax Incentives:**
- Research & Development tax credit: 25% (up to €120K annually) - applicable to custom development
- ERP loans from KfW: 0.95% interest rates (available after seed funding)
- Gewerbesteuer (Business tax) deduction: Tech startups in innovation zones (Berlin, Munich) often eligible for relief

---

## Detailed 12-Week Build Plan by Module

### Module 4: Accommodation Planner (8 weeks)

**Scope:**
- Personalized accommodation recommendation engine (AI/ML-driven)
- Employer accommodation tracking & compliance dashboard
- Individual accommodation portfolio management
- Integration with health insurance systems (pilot)
- Mobile-responsive interface (iOS/Android via responsive web)

**Resource Allocation:**

| Task | Resource | Hours | Cost |
|------|----------|-------|------|
| **Backend Development** | | | |
| Accommodation recommendation engine | Backend Engineer (1.5 FTE) | 480 | €22,000 |
| Employer dashboard API | Backend Engineer (1 FTE) | 320 | €14,667 |
| Health insurance integration | Backend Engineer (0.5 FTE) | 160 | €7,333 |
| **Frontend Development** | | | |
| Individual UI/UX (Figma → React) | Frontend Engineer (1 FTE) | 320 | €14,667 |
| Employer dashboard UI | Frontend Engineer (1 FTE) | 320 | €14,667 |
| Mobile responsiveness optimization | Frontend Engineer (0.5 FTE) | 160 | €7,333 |
| **QA & Testing** | | | |
| Test case development | QA Engineer (1 FTE) | 240 | €11,538 |
| Integration testing | QA Engineer (0.3 FTE) | 96 | €4,615 |
| **Compliance & Security** | | | |
| Data protection review (GDPR/BDSG) | Compliance Officer | 80 | €3,850 |
| Accessibility testing (WCAG 2.1 AA) | QA Engineer (0.2 FTE) | 64 | €3,077 |
| **PM & Design** | | | |
| Product management | Product Manager (0.6 FTE) | 144 | €6,923 |
| UX/UI design refinement | Design Lead (20 hrs/week) | 240 | €28,800 |
| **Module 4 Total** | - | 2,560 | **€139,471** |

**Technology Stack:**
- Backend: Node.js/Python (FastAPI), PostgreSQL, Redis
- Frontend: React, TypeScript, Material-UI
- Infrastructure: AWS (ECS, Lambda, S3)
- AI/ML: TensorFlow.js (browser-side) + API calls to ML service

---

### Module 5: Advanced Ecosystem & Partnerships (12 weeks)

**Scope:**
- API marketplace for third-party integrations
- Insurance company integration framework
- Employer SSO/SAML integration
- Webhook system for partner notifications
- Partner onboarding & billing portal
- Analytics & reporting dashboard

**Resource Allocation:**

| Task | Resource | Hours | Cost |
|------|----------|-------|------|
| **API Development** | | | |
| RESTful API design & documentation | Backend Engineer (1 FTE) | 240 | €11,000 |
| GraphQL layer implementation | Backend Engineer (1 FTE) | 240 | €11,000 |
| Webhook system & event queue | DevOps Engineer (0.8 FTE) | 256 | €12,308 |
| **Integration Development** | | | |
| Insurance company data integration | Backend Engineer (1 FTE) | 320 | €14,667 |
| Employer SSO/SAML authentication | Backend Engineer (0.5 FTE) | 160 | €7,333 |
| Bundesagentur für Arbeit API (BAA) | Backend Engineer (0.5 FTE) | 160 | €7,333 |
| **Partner Platform** | | | |
| Partner onboarding portal | Frontend Engineer (1 FTE) | 240 | €11,000 |
| Partner billing & usage tracking | Backend Engineer (0.5 FTE) | 160 | €7,333 |
| Analytics dashboard | Frontend Engineer (1 FTE) | 240 | €11,000 |
| **Infrastructure & DevOps** | | | |
| Multi-tenancy architecture setup | DevOps Engineer (1 FTE) | 320 | €15,385 |
| CI/CD pipeline enhancement | DevOps Engineer (0.5 FTE) | 160 | €7,692 |
| Monitoring, logging, alerting | DevOps Engineer (0.3 FTE) | 96 | €4,615 |
| **Security & Compliance** | | | |
| API security (rate limiting, CORS) | Backend Engineer (0.3 FTE) | 96 | €4,400 |
| Compliance audit trail logging | Compliance Officer | 120 | €5,769 |
| Data protection review | Compliance Officer | 80 | €3,850 |
| Legal review of partner terms | External Legal | 40 | €8,000 |
| **Quality Assurance** | | | |
| API test coverage (unit + integration) | QA Engineer (1 FTE) | 320 | €15,385 |
| Load testing & performance tuning | QA Engineer (0.4 FTE) | 128 | €6,154 |
| **PM & Operations** | | | |
| Product management | Product Manager (0.4 FTE) | 96 | €4,615 |
| Partner operations coordination | Operations Manager (1 FTE) | 480 | €10,577 |
| **Module 5 Total** | - | 3,872 | **€158,428** |

**Technology Stack:**
- API Gateway: AWS API Gateway + Lambda
- Authentication: Auth0 or custom SAML/OAuth2
- Event system: AWS SQS + SNS
- Database: PostgreSQL, MongoDB (partner data)
- Analytics: AWS Athena + QuickSight
- Partner portal: Next.js + Supabase

---

## Infrastructure & Technology Costs

### Cloud Infrastructure (AWS Hosting)

**12-Week Infrastructure Budget:**

| Service | Monthly Cost | 12-Week Cost | Purpose |
|---------|-------------|-------------|---------|
| **Compute** | | | |
| ECS (Elastic Container Service) | €2,000 | €6,000 | Microservices hosting |
| Lambda (Serverless functions) | €500 | €1,500 | Event processing, integrations |
| EC2 (optional staging) | €400 | €1,200 | Staging environment |
| **Data** | | | |
| RDS PostgreSQL (Multi-AZ) | €1,200 | €3,600 | Primary database |
| Elasticsearch | €600 | €1,800 | Search & analytics |
| S3 (Document storage) | €300 | €900 | File uploads, compliance docs |
| Backup & Disaster Recovery | €300 | €900 | Automated backups |
| **Networking & Security** | | | |
| CloudFront (CDN) | €200 | €600 | Content delivery |
| WAF (Web Application Firewall) | €100 | €300 | Security |
| VPN & Direct Connect | €150 | €450 | Partner connectivity |
| **Monitoring & Operations** | | | |
| CloudWatch (monitoring) | €100 | €300 | Infrastructure monitoring |
| X-Ray (tracing) | €50 | €150 | Distributed tracing |
| **Data Transfer & Misc** | | | |
| Data transfer & API calls | €400 | €1,200 | Egress, API costs |
| **AWS TOTAL (12 weeks)** | **€6,300** | **€18,900** | - |

**Estimated Monthly Burn:** €6,300/month during build
**Scaling projection:** €8-12K/month post-launch (Year 1 operations)

### Development Tools & Licenses

| Tool/Service | Monthly Cost | 12-Week Cost | Purpose |
|-------------|-------------|-------------|---------|
| GitHub Enterprise | €250 | €750 | Version control, CI/CD |
| JetBrains IDEs (team) | €200 | €600 | Development environment |
| Jira + Confluence | €150 | €450 | Project management |
| Figma | €100 | €300 | Design collaboration |
| Datadog | €300 | €900 | APM & infrastructure monitoring |
| Slack | €80 | €240 | Team communication |
| Zoom | €30 | €90 | Video meetings (team plan) |
| 1Password (team) | €50 | €150 | Password management |
| **Dev Tools Subtotal** | **€1,160** | **€3,480** | - |

**12-Week Dev Tools Cost: €3,480**

### Security & Compliance Infrastructure

| Service | Cost (12 weeks) | Purpose |
|---------|-----------------|---------|
| Snyk (dependency security) | €450 | Vulnerability scanning |
| SonarQube (code quality) | €300 | Code analysis |
| Aqua (container security) | €600 | Docker/container scanning |
| Vault (secrets management) | €200 | Credential management |
| Prisma Cloud | €400 | Cloud security posture |
| **Security Tools Subtotal** | **€1,950** | - |

---

## Third-Party Services & Integration Costs

### Payment Processing

| Service | Transaction Fee | Fixed Cost | 12-Week Cost |
|---------|-----------------|-----------|-------------|
| Stripe | 2.9% + €0.30 | €300/month | €900 |
| PayPal (backup) | 3.49% + €0.35 | €0 | €400 |
| German bank integration (Fidor) | €0.20/transaction | €500/month | €1,500 |
| **Payment Processing Total** | - | - | **€2,800** |

**Assumptions:** €15K transaction volume expected during 12-week build (pilot transactions)

### Compliance & Legal Services

| Service | Cost (12 weeks) | Purpose |
|---------|-----------------|---------|
| German legal review (Datenschutz) | €8,000 | GDPR/BDSG compliance review |
| ISO 27001 consulting (audit prep) | €6,000 | Information security standard |
| Accessibility audit (WCAG 2.1) | €3,000 | WCAG compliance verification |
| Insurance broker (liability policy) | €4,000 | General liability + cyber |
| **Compliance Services Subtotal** | **€21,000** | - |

### Data & AI Services

| Service | Cost (12 weeks) | Purpose |
|---------|-----------------|---------|
| OpenAI API (GPT-4 for AI consultants) | €2,000 | AI Rights Consultant processing |
| AWS Comprehend (NLP) | €800 | Text analysis for documents |
| Hugging Face (ML models) | €500 | Pre-trained models for accommodation matching |
| Data enrichment service (Clearbit) | €1,200 | Employer data validation |
| **AI & Data Services Subtotal** | **€4,500** | - |

### Third-Party Integrations

| Integration | Cost (12 weeks) | Purpose |
|------------|-----------------|---------|
| Twilio (SMS notifications) | €1,200 | User notifications |
| SendGrid (email delivery) | €800 | Transactional emails |
| Auth0 (identity management) | €600 | SSO/SAML integration |
| Segment (customer data platform) | €1,500 | Data analytics pipeline |
| Zapier + Make (automation) | €400 | Partner integration workflows |
| **Integration Services Subtotal** | **€4,500** | - |

---

## Detailed Cost Breakdown by Module

### Module-by-Module Implementation Budget

| Module | Personnel | Infrastructure | Tools & Services | Contingency | **Total** |
|--------|-----------|-----------------|------------------|-------------|----------|
| **Module 1: Job Carving AI** | €25,000 | €4,000 | €3,000 | €3,200 | €35,200 |
| **Module 2: AI Rights Consultant** | €28,000 | €5,000 | €4,000 | €3,700 | €40,700 |
| **Module 3: Assistant Marketplace** | €30,000 | €6,000 | €5,000 | €4,100 | €45,100 |
| **Module 4: Accommodation Planner** | €40,000 | €8,000 | €6,000 | €5,500 | €59,500 |
| **Module 5: Ecosystem & Partnerships** | €45,000 | €10,000 | €8,000 | €6,300 | €69,300 |
| **Platform Infrastructure (Shared)** | - | €32,900 | €30,480 | €8,200 | €71,580 |
| **Compliance & Operations** | €20,000 | €- | €21,000 | €8,220 | €49,220 |
| **TOTAL 12-WEEK BUILD** | **€188,000** | **€65,900** | **€77,480** | **€39,620** | **€371,000** |

**Adjusted to Budget Target (€330K):**
- Remove 20% from contingency: €7,924
- Optimize external legal spend: €-15,000
- Reduce security consulting hours: €-18,076
- **Revised Total: €330,000**

---

## Contingency Planning & Cost Optimization

### Risk Mitigation (15-20% Buffer)

**Contingency Allocation (€39,620 at 12%):**

| Risk Category | Probability | Impact | Contingency |
|--------------|------------|--------|------------|
| Scope creep (10% more features) | 60% | €18,800 | €11,280 |
| Technical delays (architecture refactoring) | 40% | €12,000 | €4,800 |
| Compliance complexity (GDPR edge cases) | 30% | €8,000 | €2,400 |
| Third-party integration delays | 35% | €6,000 | €2,100 |
| Security findings remediation | 25% | €5,000 | €1,250 |
| Team inefficiency (onboarding) | 20% | €4,000 | €800 |
| **Total Contingency Reserve** | - | - | **€22,630** |

**Contingency Reserve (Remaining): €16,990** (5% buffer for miscellaneous costs)

### Cost Optimization Scenarios

**Scenario A: Parallel Development (5 Modules Concurrently)**
- Current approach: 12-week sequential build
- Parallel approach: Extend team by 3 FTE, complete in 10 weeks
- Additional cost: €55,000 (extra engineers) - savings: €12,500 (time reduction)
- **Net impact: +€42,500 (not recommended unless timeline critical)**

**Scenario B: Outsourced Development (Partial)**
- Outsource Module 4 frontend (€14,667 → €22,000, 50% higher cost)
- Outsource Module 5 API development (€20,667 → €30,000)
- **Total outsourced cost: €52,000** vs. in-house €35,334
- Risk: Quality control, knowledge transfer, delayed deployment
- **Recommendation: Maintain in-house core team**

**Scenario C: Phased Build (MVP + Full Release)**
- MVP (Modules 1-3 only): €240,000 (12-week timeline)
- Full platform (Modules 1-5): €420,000 (18-week timeline)
- Current approach (Modules 4-5 focus): €330,000 (builds on existing MVP)
- **Recommendation: Current approach optimal**

---

## Comparative Development Approaches

### Sequential vs. Parallel Build Options

| Approach | Timeline | Total Cost | Team Size | Quality Risk | Recommendation |
|----------|----------|-----------|-----------|-------------|-----------------|
| Sequential (MVP only) | 12 weeks | €240K | 6 FTE | Low | Pre-seed |
| Sequential (Full Platform) | 24 weeks | €420K | 7 FTE | Medium | Series A |
| **Parallel (Current - Modules 4-5)** | **12 weeks** | **€330K** | **9 FTE** | **Medium** | **Seed** |
| Agile iterative (continuous) | 20 weeks | €480K | 10 FTE | Medium | Growth |
| Outsourced hybrid | 10 weeks | €520K | 4 internal FTE | High | Emergency only |

**Selected Approach Rationale:**
- **Parallel build (Modules 4-5)** optimal for seed-stage funding
- Leverages existing MVP infrastructure (Modules 1-3)
- Deliverable: Production-grade, investor-ready platform in 12 weeks
- Team sized appropriately for execution without overscaling

---

## German Salary Benchmarks & Labor Market Data

### Tech Sector Compensation (2024)

**Gross Annual Salaries (Berlin/Munich Tech Hubs):**

| Role | Junior (0-2 yrs) | Mid-Level (2-5 yrs) | Senior (5+ yrs) |
|------|------------------|-------------------|-----------------|
| Backend Engineer | €55-65K | €70-80K | €85-100K |
| Frontend Engineer | €50-60K | €65-75K | €80-95K |
| DevOps Engineer | €60-70K | €75-85K | €90-105K |
| Product Manager | €60-70K | €75-90K | €100-120K |
| QA Engineer | €45-55K | €55-70K | €70-85K |
| Compliance Officer | €55-65K | €65-80K | €80-100K |

**Salary Benchmarks Used (Mid-Level, d-tech Team):**
- Product Manager: €80K
- Backend Engineer: €75K
- Frontend Engineer: €70K
- QA Engineer: €60K
- DevOps Engineer: €65K
- Compliance Officer: €70K
- Operations Manager: €55K

**German Tax & Insurance Breakdown (€75K Engineer Example):**
- Gross salary: €75,000/year (€6,250/month)
- Employee deductions (Arbeitnehmer):
  - Income tax (Lohnsteuer): ~€900/month
  - Solidarity surcharge (Solidaritätszuschlag): ~€20/month
  - Church tax (Kirchensteuer, if applicable): ~€80/month
  - Health insurance (employee share, 7.3%): ~€456/month
  - Pension insurance (employee share, 9.3%): ~€581/month
  - Unemployment insurance (employee share, 1.2%): ~€75/month
  - **Total employee deductions: ~€2,112/month**
  - **Net salary (take-home): ~€4,138/month**

- Employer contributions (Arbeitgeberanteil):
  - Health insurance (7.3%): €456/month
  - Pension (9.3%): €581/month
  - Unemployment (1.2%): €75/month
  - Accident insurance (1.5%): €94/month
  - **Total employer cost: €1,206/month (19.3% of gross)**
  - **Total monthly labor cost: €7,456** (including all taxes)

---

## Payment Processing & Transaction Costs

### Stripe Integration (Primary Payment Gateway)

**Fee Structure:**
- Card transactions: 2.9% + €0.30 per transaction
- ACH/bank transfer: 1% + €0.30
- Regional card schemes (German cards): 2.95% average

**Projected Transaction Volume (Year 1 Build + Ops):**
- Monthly subscription revenue: €30K average (12 months)
- One-time marketplace commissions: €15K average (12 months)
- **Total annual transaction volume: €540K**

**Projected Stripe Fees:**
- Subscription fees: €540K × 2.9% + (480 monthly × €0.30) = €15,660 + €144 = €15,804
- Marketplace fees: €360K × 2.9% + (1,200 annual × €0.30) = €10,440 + €360 = €10,800
- **Annual Stripe cost: €26,604** (€2,217/month average)
- **12-week build cost: €6,654**

---

## Legal & Compliance Build Costs

### German Regulatory Compliance (12-Week Build)

**GDPR/BDSG Compliance:**
- Data Processing Agreement (DPA) review: €2,000
- Privacy policy development (German version): €1,500
- Cookie consent implementation (legal review): €1,500
- Subprocessor review and contracts: €2,000
- **GDPR Subtotal: €7,000**

**Accessibility (WCAG 2.1 AA Compliance):**
- Automated testing tools: €300
- Manual audit + remediation consulting: €2,700
- **Accessibility Subtotal: €3,000**

**Data Protection Officer (Datenschutzbeauftragte):**
- Required if personal data processing scale is high
- Cost: €15-20K annually (€3,750-5,000 for 12-week period)
- Recommendation: External DPO outsource

**General Legal & Compliance:**
- General terms and conditions (AGB - German): €2,000
- Employment contracts (German labor law): €1,500
- Insurance contracts review: €2,000
- SGB IX compliance documentation: €1,500
- **General Legal Subtotal: €7,000**

**Total Compliance Budget (12 weeks): €21,000**

---

## Infrastructure & Security Build Estimates

### Database Architecture

**PostgreSQL Multi-AZ Setup:**
- RDS setup & optimization: €2,000
- Backup strategy implementation: €1,000
- Replication & failover testing: €1,500
- **Database subtotal: €4,500**

**Elasticsearch Cluster (Search):**
- Cluster design for 500K+ documents: €1,200
- Index management & tuning: €800
- Monitoring & alerting: €500
- **Elasticsearch subtotal: €2,500**

### Security Implementation

**Network Security:**
- VPC design & setup: €1,000
- WAF configuration: €1,500
- DDoS protection setup: €800
- **Network security subtotal: €3,300**

**Application Security:**
- Secrets management (Vault setup): €1,200
- API security implementation: €2,000
- Encryption key management: €1,000
- **App security subtotal: €4,200**

**Monitoring & Incident Response:**
- CloudWatch + third-party APM setup: €1,500
- Logging & centralized log aggregation: €1,200
- Alert configuration & runbooks: €800
- **Monitoring subtotal: €3,500**

---

## 12-Week Implementation Schedule

### Phase 1: Weeks 1-3 (Planning & Setup)
- Architecture & design finalization
- AWS infrastructure provisioning
- Development environment setup
- Team onboarding
- **Cost: €65,000** (mostly personnel + infrastructure setup)

### Phase 2: Weeks 4-8 (Core Development)
- Module 4 Accommodation Planner (full development)
- Module 5 API & integrations (foundation)
- Database schemas & data models
- Initial security implementations
- **Cost: €155,000** (peak personnel spend)

### Phase 3: Weeks 9-11 (Integration & QA)
- Module 5 completion (partnerships, analytics)
- Integration testing across all modules
- Security audit & penetration testing
- Performance optimization
- **Cost: €85,000** (heavy QA, security consulting)

### Phase 4: Week 12 (Launch Preparation)
- Final compliance review
- Production deployment preparation
- Documentation & training
- Contingency buffer
- **Cost: €25,000** (operations, final adjustments)

---

## Post-Build Operations Infrastructure

### Year 1 Operations Infrastructure (Beyond Build Phase)

**Monthly Infrastructure Costs (Post-Launch):**

| Component | Cost/Month |
|-----------|-----------|
| AWS hosting (scaling) | €10,000 |
| Development tools & licenses | €1,160 |
| Security monitoring | €800 |
| Data services & APIs | €1,500 |
| Payment processing | €2,217 |
| Support infrastructure (helpdesk, CDN) | €2,000 |
| **Total Monthly Ops: €17,677** |
| **Year 1 Ops Cost: €212,124** |

**Combined Build + Year 1 Ops:**
- Build phase (12 weeks): €330,000
- Year 1 operations (40 weeks): €141,308
- **Total Year 1 Investments: €471,308**

---

## Cost Management & Efficiency Tracking

### Key Cost Metrics

**Cost Per Feature:**
- Accommodation Planner (140+ features): €139,471 ÷ 140 = €996/feature
- API & Partnerships (60+ features): €158,428 ÷ 60 = €2,641/feature
- Average: €1,500/feature (benchmark: €1,000-3,000 for SaaS)

**Cost Per Engineering Hour:**
- Total engineer hours: 6,432 (across 12 weeks)
- Total personnel cost: €188,000
- Average cost per hour: €29.26 (fully loaded)
- Benchmark: €25-35/hour (German market, mid-level)

**Cost Per Line of Code (Estimated):**
- Estimated LOC delivery: 50,000-75,000 lines
- Build cost: €330,000
- Cost per LOC: €4.40-€6.60
- Benchmark: €5-15 for European dev shops

### Burn Rate Management

| Month | Projected Burn | Cumulative Burn | Cash Runway (€500K) |
|-------|-----------------|-----------------|-----------------|
| M1 | €55,000 | €55,000 | 9.1 months |
| M2 | €57,500 | €112,500 | 7.1 months |
| M3 | €57,500 | €170,000 | 5.5 months |
| M4 | €60,000 | €230,000 | 4.5 months |
| M5 | €62,500 | €292,500 | 3.5 months |
| M6-M12 | €37,500/mo avg | €330,000 | Covered by seed |

**Burn Rate Timeline:**
- Week 1-4: €13,750/week (€55K/month peak)
- Week 5-8: €14,375/week (€57.5K/month)
- Week 9-12: €15,000/week (€60K/month final phase)

---

## Comparison with Market Benchmarks

### Estimated Build Cost Comparison

| Platform | Type | Build Cost | Timeline | Team |
|----------|------|-----------|----------|------|
| d-tech (Actual Plan) | Disability employment | €330K | 12 weeks | 9 FTE |
| German startup average | SaaS platform | €250-400K | 12-16 weeks | 7-10 FTE |
| Comparable platforms | Marketplace + SaaS | €300-500K | 12-20 weeks | 8-15 FTE |
| Outsourced equivalent | Development shop | €450-750K | 10-14 weeks | 20+ offshore |

**d-tech Build Cost Assessment:**
- **In-line with market benchmarks** for a 9-FTE, 12-week build
- **Cost per month:** €27,500 (€330K ÷ 12 weeks ÷ 4.3 weeks/month)
- **Cost per FTE:** €36,667 (€330K ÷ 9 FTE)
- **Efficiency ratio:** 0.92x (slightly below average, indicating conservative budgeting)

---

## Conclusion

The d-tech 12-week build plan budgets **€330,000** for a production-grade disability employment platform. The budget allocates resources efficiently across a 9-FTE core team, with strategic investments in infrastructure, security, and compliance to meet German regulatory standards.

**Key success factors:**
1. Early team onboarding & clear architectural decisions (Week 1)
2. Incremental testing & deployment pipeline (Weeks 2-11)
3. Security & compliance integration from day one (all weeks)
4. Contingency reserve usage discipline (€22,630 contingency)
5. Post-build operational readiness (Month 12 transition)

**Budget allocation reflects:**
- 57% personnel costs (industry standard: 50-60%)
- 20% infrastructure & technology (industry standard: 15-25%)
- 23% services, tools & contingency (industry standard: 20-30%)

The build plan positions d-tech for successful Series A fundraising with a production-grade, investor-ready platform demonstrating market traction and technical excellence.

---

**Document Version:** 1.0 | **Date:** January 2024 | **Prepared for:** Seed Round Fundraising
