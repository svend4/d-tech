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

