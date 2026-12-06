# Personal Budget Calculator - 12-Week Implementation Roadmap

## Overview

This guide provides a week-by-week implementation plan for building the Personal Budget Calculator from zero to production-ready MVP. Total effort: ~500-600 development hours across 4-5 person team.

**Timeline:** 12 weeks (3 months)
**Team:** 2 backend engineers, 1 frontend engineer, 1 QA, 1 DevOps/infrastructure engineer, 1 product manager (part-time)
**Budget:** €80-120K (salaries + infrastructure + third-party services)
**Deployment Target:** Staging (week 10), Production (week 12)

---

## Phase 1: Foundation & Setup (Weeks 1-2)

### Week 1: Project Setup & Architecture Planning

**Goals:** Get team aligned, infrastructure ready, develop from day 1

**Tasks:**

1. **Team Kickoff Meeting (Day 1)**
   - Review requirements (02-TECHNICAL-ARCHITECTURE.md, 05-CALCULATION-FORMULAS.md)
   - Assign ownership (backend lead, frontend lead, etc.)
   - Define daily standup time (10:00 CET recommended)
   - Set communication norms (Slack for quick q's, weekly review meetings)

2. **Repository Setup (Day 1-2)**
   ```bash
   # Create GitHub repository
   git init d-tech-pbcalc
   git branch -b development  # Main dev branch
   git branch -b staging      # Staging branch
   git branch -b main         # Production branch (protected)
   
   # Create .gitignore (Python + Node)
   # Create CONTRIBUTING.md (pull request process)
   # Create README.md (project overview)
   ```

3. **Local Development Environment (Day 2-3)**
   ```bash
   # Create docker-compose.dev.yml
   # Services: PostgreSQL, Redis, pgAdmin (DB admin), Mailhog (email testing)
   
   docker-compose -f docker-compose.dev.yml up -d
   
   # Verify all services running:
   # - PostgreSQL: localhost:5432
   # - Redis: localhost:6379
   # - pgAdmin: localhost:5050
   # - Mailhog: localhost:1025
   ```

4. **Database Schema Design (Day 3-4)**
   - Review schema from 02-TECHNICAL-ARCHITECTURE.md
   - Create Alembic migration files for initial schema
   - Create seed data script (Länder rules, test users)
   - Run migrations locally

5. **Backend Scaffolding (Day 4)**
   ```bash
   # Create FastAPI project structure
   src/
   ├── main.py                 # FastAPI app
   ├── config.py              # Configuration
   ├── database.py            # DB connections
   ├── models/
   │   ├── __init__.py
   │   ├── user.py
   │   ├── disability.py
   │   ├── budget.py
   │   └── audit.py
   ├── schemas/               # Pydantic schemas
   ├── routers/               # API endpoints
   ├── services/              # Business logic
   │   ├── calculation.py     # Main calculator
   │   ├── compliance.py      # SGB IX validation
   │   └── leichte_sprache.py # Simple language
   ├── utils/
   │   ├── auth.py           # JWT + permissions
   │   ├── errors.py         # Custom exceptions
   │   └── logging.py        # Audit trail
   └── tests/
       ├── unit/
       ├── integration/
       └── conftest.py       # pytest config
   ```

6. **Frontend Scaffolding (Day 4)**
   ```bash
   # Create React/Vue project
   npm create vite@latest d-tech-frontend -- --template react
   
   Project structure:
   src/
   ├── components/
   │   ├── forms/
   │   │   ├── DisabilityForm.jsx
   │   │   ├── WorkStatusForm.jsx
   │   │   └── NeedsForm.jsx
   │   ├── results/
   │   │   ├── BudgetResult.jsx
   │   │   └── LeichteSprache.jsx
   │   └── layout/
   ├── pages/
   │   ├── Home.jsx
   │   ├── Calculator.jsx
   │   └── Results.jsx
   ├── services/
   │   └── api.js            # API client
   ├── store/                # State management (Redux Toolkit)
   └── styles/
   ```

7. **CI/CD Pipeline Setup (Day 5)**
   - GitHub Actions workflow for tests on every push
   - Linting (flake8, black for Python; ESLint for JavaScript)
   - Docker image building
   - Deploy to staging automatically

---

### Week 2: Core Backend - Calculation Engine

**Goals:** Implement budget calculation logic, all test cases passing

**Tasks:**

1. **Calculate Service Implementation (Day 1-2)**
   - Implement `PersonalBudgetCalculator` class (from code/budget_calculator.py)
   - Implement helper methods:
     - `_get_base_allowance(laender_code)`
     - `_get_disability_multiplier(disabilities, severity)`
     - `_get_work_status_multiplier(status, hours)`
     - `_calculate_nba(needs)`
     - `_apply_income_reduction(budget, income)`
   - Implement validation methods:
     - `_validate_medical_documentation()`
     - `_validate_needs()`
     - `_check_laender_maximum()`
   - Add logging for every calculation step

2. **Database Models (Day 2-3)**
   - Create SQLAlchemy models from schema (04-TECHNICAL-ARCHITECTURE.md)
   - Create migration files:
     ```bash
     alembic revision -m "Create users table"
     alembic revision -m "Create disability_assessments table"
     alembic revision -m "Create personal_budgets table"
     alembic revision -m "Create sgb_ix_rules table"
     alembic upgrade head
     ```
   - Seed database with:
     - All 16 Länder base allowances and maximums
     - Sample users (Julia, Marcus, Petra)
     - SGB IX rules reference data

3. **Unit Tests (Day 3-5)**
   - Test suite for calculation logic (40+ tests)
   - Test cases by module:
     - Base allowance lookup (all 16 Länder)
     - Disability multiplier (all 7 grades + special cases like blind/deaf)
     - Work status multiplier (9 statuses)
     - NBA calculation (hourly + flat costs)
     - Income reduction (5 brackets)
     - Budget capping (Länder maximums)
   - Edge cases:
     - Multiple disabilities
     - Income exactly at threshold
     - Budget exceeding Länder max
     - Missing documentation
   - Expected: 90%+ code coverage

4. **API Endpoint: /calculate (Day 4-5)**
   ```python
   @router.post("/api/v1/budgets/calculate")
   async def calculate_budget(request: BudgetCalculationRequest) -> BudgetCalculationResult:
       """
       Main calculation endpoint
       Input: disability profile, work status, needs
       Output: calculated budget, justification, approval likelihood
       """
       calculator = PersonalBudgetCalculator()
       result = calculator.calculate(...)
       return result
   ```

---

## Phase 2: Validation & Compliance (Weeks 3-4)

### Week 3: SGB IX Compliance & Leichte Sprache

**Goals:** Ensure legal compliance, simple language output working

**Tasks:**

1. **SGB IX Compliance Service (Day 1-3)**
   - Create `SGBIXComplianceChecker` class:
     - Validate that calculation follows §29 rules
     - Check that needs are justified per §33
     - Verify no "unreasonable" need claims
     - Generate legal citation for every cost component
   - Load SGB IX rules from configuration:
     ```json
     {
       "version": "sgb_ix_2024_v1",
       "rules": [
         {
           "laender": "BE",
           "base_allowance": 400,
           "max_budget": 3500,
           "approvals_required_above": 2500
         }
       ]
     }
     ```
   - Test against Julia/Marcus/Petra examples (should validate correctly)

2. **Leichte Sprache Layer (Day 3-5)**
   - Create `LeichteSpracheTransformer` class:
     - Convert technical terms to simple words
     - Format numbers in German style (€1.550 not €1550)
     - Add emoji and visual separators
     - Create bullet-point explanations (not paragraphs)
   - Example transformations:
     ```
     Technical: "Base allowance €400 × disability severity 2.5 × work status 1.0 = €1,000"
     Leichte Sprache: "
     Du bekommst €400 als Anfang.
     Weil du blind bist, wird das 2,5-mal genommen.
     Das sind €1.000.
     "
     ```
   - Test with 20 real examples
   - Accessibility: test with screen readers (NVDA/JAWS)

3. **Glossary & Terminology (Day 5)**
   - Create `leichte-sprache-glossary.json` with 100+ terms:
     ```json
     {
       "term": "Persönliches Budget",
       "simple": "Geld für deine Unterstützung",
       "example": "Du bekommst €1.500 pro Monat als Persönliches Budget."
     }
     ```
   - Use glossary in API responses to provide definitions on-demand

---

### Week 4: Documentation & Compliance Review

**Goals:** Legal review complete, documentation perfect, ready for external audit

**Tasks:**

1. **Legal Review (Day 1-2)**
   - Engage German lawyer specializing in disability law
   - Review calculation logic against §29 SGB IX
   - Review sample outputs (Julia/Marcus/Petra) for correctness
   - Request formal opinion: "Is this calculation method compliant?"
   - Budget: €2,000-3,000
   - Deliverable: Signed legal opinion

2. **GDPR/Data Protection Review (Day 2-3)**
   - Engage data protection officer (DPO) or consultant
   - Review:
     - Data collection (what personal data do we need?)
     - Storage (German servers? Encryption?)
     - User rights (can users export/delete their data?)
     - Retention (how long do we keep data?)
   - Request GDPR audit checklist completion
   - Budget: €1,500-2,500

3. **Accessibility Audit (Day 3-4)**
   - Use automated tools: Wave, Lighthouse, axe
   - Manual testing with screen readers (NVDA/JAWS)
   - Keyboard-only navigation testing
   - Color contrast check
   - Target: WCAG 2.1 AA compliance + BITV 2.0 (German law)
   - Deliverable: Accessibility audit report + fixes list

4. **Documentation (Day 4-5)**
   - API documentation (auto-generated from FastAPI)
   - Deployment guide
   - Testing guide
   - Architecture decision record (ADR)
   - Troubleshooting guide

---

## Phase 3: User Interface & Integration (Weeks 5-6)

### Week 5: Frontend Implementation

**Goals:** Complete, functional UI for all calculation steps

**Tasks:**

1. **Form Components (Day 1-3)**
   - Create form for each step:
     1. **Länder Selection**: Dropdown (all 16 Länder)
     2. **Disability Assessment**: 
        - Disability type (checkboxes: blind, deaf, wheelchair, cognitive, chronic, other)
        - Severity grade (dropdown: A-G)
        - Medical documentation date picker
     3. **Work Status**:
        - Status dropdown (9 options)
        - Weekly hours input (number)
        - Employment details (optional: employer name, job title)
     4. **Income**: Monthly income input (optional)
     5. **Needs**: Dynamic list of needs (add/remove)
        - For each need: type, description, hourly rate OR monthly cost
        - Priority dropdown (critical/important/optional)
   - Each form with field validation (Zod schema)
   - Leichte Sprache toggle on each form

2. **Results Display (Day 3-4)**
   - Display calculation breakdown:
     - Step-by-step formula visualization
     - Base budget calculation
     - Needs-based adjustment breakdown
     - Total budget
     - Approval likelihood with explanation
   - Buttons:
     - "Generate PDF Justification"
     - "Save for Later"
     - "Start Over"
     - "Print for submission to Leistungsträger"

3. **Leichte Sprache Toggle (Day 4)**
   - Checkbox to switch between technical and simple language
   - Applied to:
     - Form labels
     - Explanatory text
     - Results display
   - Use glossary for in-app definitions

4. **State Management (Day 5)**
   - Redux Toolkit store:
     - `userSlice` (current user data)
     - `calculationSlice` (calculation state + results)
     - `uiSlice` (language toggle, theme)
   - Persist to localStorage (allow "resume calculation" if user leaves)

---

### Week 6: Backend Integrations & Testing

**Goals:** API endpoints complete, frontend/backend fully integrated, E2E tests passing

**Tasks:**

1. **REST API Endpoints (Day 1-3)**
   - `POST /api/v1/budgets/calculate` - Main calculation
   - `GET /api/v1/budgets/:id` - Retrieve saved budget
   - `PUT /api/v1/budgets/:id` - Update budget
   - `POST /api/v1/budgets/:id/justification` - Generate legal text
   - `POST /api/v1/budgets/:id/documents` - Generate PDF/Word
   - `POST /api/v1/budgets/:id/verify` - Compliance check
   - `GET /api/v1/laender` - List Länder with rules
   - `GET /api/v1/glossary` - Leichte Sprache terms
   - Each endpoint with:
     - Request validation (Pydantic schema)
     - Response schema (200/400/401/500 codes)
     - Comprehensive error messages
     - Audit logging

2. **Authentication (Day 2-3)**
   - JWT token-based auth
   - User login/logout endpoints
   - Role-based access control (user vs. admin vs. advisor)
   - Token refresh mechanism (30 min expiry, 7 day refresh)
   - Endpoints: `/auth/register`, `/auth/login`, `/auth/refresh`, `/auth/logout`

3. **Document Generation (Day 3-4)**
   - Use `python-docx` to generate Word documents
   - Use `reportlab` or `weasyprint` to generate PDFs
   - Template: Justification letter with:
     - Budget calculation breakdown
     - Legal citations (§29, §33 SGB IX)
     - Leichte Sprache summary
     - Next steps for submission
   - Endpoint: `POST /api/v1/documents/generate`

4. **E2E Tests (Day 4-5)**
   - Cypress or Playwright tests:
     - User flow: Fill form → Calculate → View results → Download PDF
     - Test all disability types
     - Test all Länder
     - Test mobile responsiveness
   - Run tests on every code push (CI/CD)

---

## Phase 4: Testing & Hardening (Weeks 7-8)

### Week 7: Comprehensive Testing

**Goals:** 90%+ code coverage, all edge cases tested, performance tested

**Tasks:**

1. **Unit Test Expansion (Day 1-2)**
   - Add tests for edge cases:
     - Multiple disabilities (compound multiplier)
     - Income reduction (all brackets)
     - Länder-specific rules (all 16)
     - Needs cost calculations (hourly + flat)
     - Validation error messages
   - Target: 95%+ code coverage (aim for critical calculation logic)
   - Use pytest with coverage tracking

2. **Integration Tests (Day 2-3)**
   - Full flow: Create user → Assess disability → Enter work status → Calculate → Save
   - Database interaction tests
   - API endpoint tests with real HTTP requests
   - Test cleanup (rollback DB after each test)
   - Test all error scenarios

3. **Performance Testing (Day 3-4)**
   - Load test: Can API handle 1,000 concurrent calculation requests?
   - Use Apache JMeter or Locust
   - Target: 95% of requests < 500ms
   - Measure database query times
   - Optimize slow queries (add indexes if needed)

4. **Security Testing (Day 4-5)**
   - Automated security scan (OWASP top 10)
   - SQL injection tests (verify parameterized queries)
   - XSS prevention tests
   - CSRF token validation
   - Rate limiting tests
   - Use tools: Bandit (Python), npm audit (Node)

---

### Week 8: Bug Fixes & Optimization

**Goals:** All critical bugs fixed, performance optimized, ready for staging deployment

**Tasks:**

1. **Bug Fixes (Day 1-3)**
   - Fix any bugs identified in testing
   - Prioritize by severity (critical/high/medium/low)
   - Each fix requires test case to prevent regression

2. **Performance Optimization (Day 3-4)**
   - Database indexing review
   - Query optimization (avoid N+1 problems)
   - Caching strategy:
     - Länder rules cached in Redis (TTL 24h)
     - User profiles cached (TTL 1h)
   - Frontend optimization:
     - Code splitting (lazy load components)
     - Image optimization
     - Minification

3. **Code Quality (Day 4-5)**
   - Code review checklist
   - Black + isort (Python formatting)
   - ESLint + Prettier (JavaScript formatting)
   - Type checking (mypy for Python, TypeScript for JS)
   - Remove unused code/dead branches

---

## Phase 5: DevOps & Deployment (Weeks 9-10)

### Week 9: Staging Environment & Monitoring

**Goals:** Staging environment fully operational, monitoring/alerting working

**Tasks:**

1. **Kubernetes Cluster Setup (Day 1-2)**
   - Set up K8s cluster on German hosting (Netcup/Hetzner)
   - Create namespaces: `default`, `staging`, `production`
   - Install Helm for package management
   - Configure persistent volumes for database

2. **Docker Images (Day 2-3)**
   - Create Dockerfile for FastAPI backend
   - Create Dockerfile for React frontend
   - Multi-stage builds (optimize image size)
   - Security best practices: non-root user, minimal base images
   - Push images to container registry

3. **Helm Charts (Day 3-4)**
   - Create Helm chart for backend deployment
   - Create Helm chart for database
   - Values file for staging (3 replicas, staging config)
   - Values file for production (5 replicas, prod config)
   - Deploy to staging:
     ```bash
     helm install personal-budget-api ./charts/personal-budget-api/
     ```

4. **Monitoring & Logging (Day 4-5)**
   - Prometheus for metrics collection
   - Grafana dashboards:
     - Request rate, latency, errors
     - Database query performance
     - Pod CPU/memory
   - ELK Stack (Elasticsearch, Logstash, Kibana) for log aggregation
   - Alerting rules:
     - CPU > 80% for 5 min → alert
     - Error rate > 1% → alert
     - API response time p99 > 500ms → alert

---

### Week 10: Staging Deployment & Testing

**Goals:** Full system running on staging, real-world testing, sign-off for production

**Tasks:**

1. **Staging Deployment (Day 1-2)**
   - Deploy all components to staging
   - Run smoke tests (automated checks)
   - Load data (Länder rules, test users)
   - Verify all endpoints working

2. **Staging Testing (Day 2-4)**
   - Stakeholder testing (product team, users, disability advocates)
   - Test with real users if possible:
     - Julia (blind user) → test accessibility
     - Marcus (deaf user) → test Leichte Sprache
     - Petra (wheelchair user) → test mobile/touch targets
   - Collect feedback and log issues

3. **Performance Testing (Day 4)**
   - Re-run load tests on staging (similar to production setup)
   - Verify p99 latency < 500ms
   - Verify database performance
   - Collect baseline metrics for production comparison

4. **Security Review (Day 5)**
   - Penetration testing (hire professional tester, €2-5K)
   - OWASP top 10 manual review
   - Sign-off: Security checklist complete

---

## Phase 6: Production Deployment (Weeks 11-12)

### Week 11: Production Preparation

**Goals:** Production environment ready, runbooks written, team trained

**Tasks:**

1. **Production Infrastructure (Day 1-3)**
   - Set up production K8s cluster (HA setup)
   - Database: Primary + Standby (synchronous replication)
   - Redis: Primary + Replica (sentinel failover)
   - Load balancer: German CDN (Cloudflare Germany servers)
   - Backup strategy: Daily snapshots to encrypted storage
   - Disaster recovery: RTO 1 hour, RPO 15 min

2. **Deployment Runbooks (Day 3-4)**
   - Create detailed runbooks:
     - Blue/green deployment procedure
     - Rollback procedure
     - Emergency contact list
     - Troubleshooting guide
   - Helm values for production:
     ```yaml
     replicas: 5
     resources:
       requests:
         cpu: 500m
         memory: 512Mi
       limits:
         cpu: 1000m
         memory: 1Gi
     ```

3. **Data Protection Review (Day 4-5)**
   - Final GDPR checklist
   - Data residency verification (Germany-only)
   - Encryption verification (transit + at rest)
   - Backup encryption verification
   - User rights implementation (export/delete)

---

### Week 12: Production Deployment & Launch

**Goals:** Live in production, monitoring active, support team trained

**Tasks:**

1. **Final Verification (Day 1-2)**
   - Run all tests one more time
   - Performance baseline measurement
   - Backup test (restore from backup to verify integrity)
   - Failover test (kill database node, verify failover works)
   - Security scan (final OWASP check)

2. **Production Deployment (Day 2-3)**
   - Deploy during low-traffic window (e.g., 2am CET)
   - Blue/green deployment:
     ```bash
     # Deploy new version to "green" environment
     helm install personal-budget-api-green ./charts/ --values values-prod.yaml
     
     # Verify green environment working
     curl https://staging.personal-budget.de/api/v1/health
     
     # Switch load balancer to green
     kubectl patch service personal-budget-api -p '{"spec":{"selector":{"version":"green"}}}'
     
     # Keep blue running for 24h (easy rollback if needed)
     ```
   - Monitor logs and metrics closely during deployment

3. **Post-Deployment Verification (Day 3)**
   - Smoke tests pass
   - Logging working
   - Monitoring working
   - Alerting tested (send test alert to Slack)
   - Users can calculate budgets
   - PDFs generate correctly
   - Performance metrics baseline established

4. **Go-Live Communication (Day 3)**
   - Announce to stakeholders
   - Publish press release (if applicable)
   - Notify users (email, SMS)
   - Set up support escalation

5. **24/7 Monitoring (Day 3-5)**
   - On-call rotation established
   - Team monitors production 24/7 for first week
   - Logs reviewed hourly
   - Metrics reviewed hourly
   - Ready to rollback if critical issue

6. **Post-Launch Review (Day 5)**
   - Team retrospective
   - What went well? What could be better?
   - Lessons learned documented

---

## Development Environment Setup (Day-by-Day)

### For Backend Engineer (Python):

```bash
# Clone repo and setup
git clone https://github.com/svend4/d-tech.git
cd d-tech/01-PERSONAL-BUDGET-CALCULATOR

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Testing, linting

# Start local services
docker-compose -f docker-compose.dev.yml up -d

# Run migrations
alembic upgrade head

# Seed database
python scripts/seed_database.py

# Start FastAPI dev server
uvicorn src.main:app --reload

# API available at http://localhost:8000
# Swagger docs at http://localhost:8000/docs
```

### For Frontend Engineer (JavaScript/React):

```bash
# Setup Node
nvm use 18  # or npm install -g n && n 18

# Install dependencies
cd frontend
npm install

# Start dev server
npm run dev

# Frontend available at http://localhost:5173
```

### For QA Engineer:

```bash
# Setup testing environment
cd tests

# Run all tests
pytest tests/unit/ -v
pytest tests/integration/ -v
npm run test:e2e

# Generate coverage report
pytest --cov=src/ --cov-report=html
# Open htmlcov/index.html to view
```

---

## Handoff Checklist (End of Week 12)

Before declaring "complete," verify:

- [ ] All 12 weeks of work completed on schedule
- [ ] 95%+ code coverage (critical calculation logic)
- [ ] Zero critical/high security vulnerabilities
- [ ] All automated tests passing (unit, integration, E2E)
- [ ] Load test: 1,000 req/sec, p99 < 500ms
- [ ] WCAG 2.1 AA + BITV 2.0 accessibility compliance
- [ ] Legal review: Signed opinion on SGB IX compliance
- [ ] GDPR/data protection: Signed DPA agreements
- [ ] Deployment: Blue/green working, rollback tested
- [ ] Monitoring: Prometheus, Grafana, ELK running
- [ ] On-call: Team trained, runbooks written
- [ ] Documentation: API docs, deployment guide, troubleshooting
- [ ] Support: Help desk trained, FAQ written
- [ ] Success metrics baseline: Request rate, errors, latency measured

---

## Budget Breakdown (€80-120K)

```
Backend Development:         €30-40K  (2 engineers × 12 weeks)
Frontend Development:        €20-25K  (1 engineer × 12 weeks)
QA & Testing:               €15-20K  (1 engineer × 12 weeks)
DevOps & Infrastructure:    €10-15K  (1 engineer × 12 weeks)
Product Management:          €8-10K  (0.5 person × 12 weeks)
Third-Party Services:
  - Legal review:           €2-3K
  - Security testing:       €2-5K
  - Data protection audit:  €1.5-2.5K
Infrastructure:
  - Hosting (12 weeks):     €1-2K
  - CI/CD, monitoring:      €1-2K

Total: €90-130K
```

---

## Critical Success Factors

1. **Clear Requirements**: Team fully understands calculation formula
2. **Automated Testing**: >90% code coverage, tests run on every push
3. **Daily Communication**: 15-min standups, weekly review meetings
4. **Early Integration**: Frontend/backend integrate by week 6
5. **User Feedback**: Involve real users (Julia, Marcus, Petra) in testing
6. **Performance Focus**: Load testing by week 7, optimization by week 8
7. **Security Discipline**: Security review at each phase, not just end

---

## Common Pitfalls (Avoid These!)

1. ❌ **Skipping unit tests** → Bugs found in production
   - ✅ Write tests as you go (TDD)

2. ❌ **Hardcoding values** → Can't adapt to new Länder rules
   - ✅ Store all rules in database/config

3. ❌ **Forgetting Leichte Sprache** → Users with cognitive disabilities excluded
   - ✅ Build Leichte Sprache from day 1, not as afterthought

4. ❌ **No staging environment** → Discover problems in production
   - ✅ Deploy to staging by week 10

5. ❌ **Skipping security review** → Data breach or compliance issue
   - ✅ Security review at week 7-8, before production

6. ❌ **No disaster recovery plan** → Can't recover from database failure
   - ✅ Test disaster recovery before production

7. ❌ **Poor accessibility** → Blinds users can't use the app
   - ✅ Test with screen readers (NVDA/JAWS) throughout

---

**Last Updated:** December 2024
**Version:** 1.0
**Maintained By:** Engineering Team Lead

