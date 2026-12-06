# D-TECH Week 1 Execution Plan - Start MVP Development

**Start Date**: 2024-12-06  
**End Date**: 2024-12-13  
**Goal**: Launch Personal Budget Calculator MVP development + secure first 3 pilot customers

---

## Monday: Choose MVP Module & Setup

### Morning (2 hours) - Decision & Planning

**DECISION**: Which module to build first?

**Option A: Personal Budget Calculator** (Recommended ✅)
- Pros: Simplest, highest ROI, quick to market, can be sold standalone
- Timeline: 4 weeks to MVP
- Revenue: €50-200/month per employer
- **RECOMMENDATION**: START HERE

**Option B: Job Carving AI**
- Pros: Highest customer value, main differentiator
- Cons: Takes 8 weeks, more complex (ML/NLP), needs training data
- Timeline: 8 weeks to MVP
- **RECOMMENDATION**: Second (after Budget Calculator)

**Option C: AI Rights Consultant**
- Pros: High engagement, freemium model, good for B2C
- Cons: Lower immediate revenue, easier to copy
- Timeline: 4 weeks to MVP
- **RECOMMENDATION**: Third

**ACTION**: Make decision by Monday 10 AM

---

### Afternoon (3 hours) - Setup Development Environment

**Step 1: Create GitHub Development Branch** (30 min)
```bash
cd /mnt/session/outputs
git checkout -b develop
git push origin develop

# Configure branch protection rules:
# - Require pull request reviews
# - Require status checks (tests) to pass
# - Restrict who can push to main
```

**Step 2: Setup Local Development** (45 min)

Create new directory structure:
```bash
mkdir -p src/personal-budget-calculator
mkdir -p tests/unit tests/integration tests/e2e
mkdir -p infrastructure
mkdir -p docs

# Create basic Python structure
touch src/__init__.py
touch src/personal-budget-calculator/__init__.py
touch src/personal-budget-calculator/calculator.py
touch src/personal-budget-calculator/validators.py
touch src/personal-budget-calculator/api.py
```

**Step 3: Install Development Tools** (45 min)
```bash
# Python development environment
python3 -m venv venv
source venv/bin/activate

# Install testing framework
pip install pytest pytest-cov pytest-mock

# Install code quality tools
pip install black flake8 mypy

# Install dependencies (from spec)
pip install fastapi uvicorn pydantic sqlalchemy psycopg2-binary

# Install documentation
pip install sphinx sphinx-rtd-theme

# Create requirements.txt
pip freeze > requirements.txt
```

**Step 4: Create CI/CD Pipeline** (45 min)

Create `.github/workflows/tests.yml`:
```yaml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: pytest tests/ -v --cov=src/
      - run: black --check src/
      - run: flake8 src/
```

**Step 5: Document Setup** (15 min)

Create `DEVELOPMENT_SETUP.md`:
```markdown
# D-TECH Development Setup

## Prerequisites
- Python 3.11+
- PostgreSQL 14+
- Redis 7+
- Docker

## Quick Start
1. `git clone https://github.com/svend4/d-tech.git`
2. `cd d-tech && python -m venv venv`
3. `source venv/bin/activate`
4. `pip install -r requirements.txt`
5. `pytest tests/ -v`

## Common Commands
- Run tests: `pytest tests/ -v`
- Format code: `black src/`
- Check quality: `flake8 src/`
- Run API: `uvicorn src.personal_budget_calculator.api:app --reload`
```

**ACTION ITEMS FOR MONDAY**:
- [ ] Decision on MVP module made
- [ ] `develop` branch created
- [ ] Directory structure set up
- [ ] Python environment configured
- [ ] CI/CD pipeline created
- [ ] Development setup documented

---

## Tuesday: MVP Specification Review

### Morning (2 hours) - Deep Dive into Specification

**Read These Files** (from your repository):
1. `01-PERSONAL-BUDGET-CALCULATOR/01-SPECIFICATION.md` (643 lines)
   - Understand all requirements
   - Identify edge cases
   - Note SGB IX compliance requirements

2. `01-PERSONAL-BUDGET-CALCULATOR/02-TECHNICAL-ARCHITECTURE.md` (300 lines)
   - Database schema
   - API endpoints
   - Integration points

3. `01-PERSONAL-BUDGET-CALCULATOR/05-CALCULATION-FORMULAS.md` (770 lines)
   - All math formulas
   - SGB IX limits
   - Examples

**Create Implementation Checklist** (use spreadsheet):

| Feature | Complexity | Estimated Hours | Owner | Status |
|---------|-----------|-----------------|-------|--------|
| Core Calculation Engine | High | 20 | Engineer A | Backlog |
| Input Validation | Medium | 10 | Engineer A | Backlog |
| REST API | Medium | 15 | Engineer B | Backlog |
| Database Schema | Low | 8 | Engineer A | Backlog |
| Unit Tests | High | 20 | Engineer A | Backlog |
| Integration Tests | Medium | 10 | Engineer B | Backlog |
| Documentation | Low | 8 | Engineer A | Backlog |
| Deployment | Medium | 12 | DevOps | Backlog |
| **TOTAL** | - | **103 hours** | - | - |

**ACTION ITEMS FOR TUESDAY**:
- [ ] All spec files read and understood
- [ ] Implementation checklist created
- [ ] Questions documented (ask team)
- [ ] Success criteria defined
- [ ] 103-hour estimate confirmed/adjusted

---

### Afternoon (3 hours) - Create Sprint Backlog

**Create GitHub Project** (GitHub Projects tab):
1. Name: "Personal Budget Calculator MVP"
2. Add columns: Backlog | Ready | In Progress | In Review | Done
3. Create issues for each feature:

**Example GitHub Issue**:
```
Title: Core Calculation Engine
Description:
Implement the main budget calculation logic per SGB IX formula.

Acceptance Criteria:
- [ ] Accepts all 15 input parameters from spec
- [ ] Calculates all 8 output values correctly
- [ ] 42 unit tests passing
- [ ] Handles all edge cases (min/max SGB IX limits)

Estimate: 20 hours
Priority: 1 (must have for MVP)
```

**Create Issues for Each Component**:
1. Core Calculation Engine (20 hours)
2. Input Validators (10 hours)
3. REST API Endpoints (15 hours)
4. Database Integration (8 hours)
5. Unit Tests (20 hours)
6. Integration Tests (10 hours)
7. Documentation (8 hours)

**ACTION ITEMS FOR TUESDAY AFTERNOON**:
- [ ] GitHub Project created
- [ ] All major features added as issues
- [ ] Issues linked to specification docs
- [ ] Acceptance criteria defined for each
- [ ] Team assigned to issues

---

## Wednesday: Customer Discovery Calls

### Morning (3 hours) - Prepare Sales Pitch

**Create 1-Page Pitch Document** (from your business plan):

```
D-TECH Personal Budget Calculator

Problem:
German employers spend 40+ hours annually calculating SGB IX personal budgets
manually. 85% make calculation errors. No standardized compliance process.

Solution:
AI-powered calculator that:
- Calculates budgets in <1 second (vs. 2 hours manually)
- Guarantees SGB IX compliance (§29-35 requirements)
- Generates legal documentation for audits
- Integrates with existing HR systems

Value Proposition:
- Save €2,000/year per HR person in manual calculation time
- Reduce audit risk (100% SGB IX compliant)
- Access to 1.2M+ disabled workers wanting personal budgets
- Build ESG/diversity metrics automatically

Pricing:
€200/month (Starter) - up to 10 calculations/month
€500/month (Professional) - unlimited + compliance reports
€1,000+/month (Enterprise) - API access + custom integrations

Success Metrics:
- 50+ customers in Year 1
- €500K+ annual recurring revenue
- 90%+ customer retention
```

**Create Email Template**:
```
Subject: Save 40+ Hours/Year on SGB IX Budget Calculations

Hi [HR Director Name],

We help German HR teams automate SGB IX personal budget calculations.

Your team could:
✓ Calculate budgets in <1 second (not 2 hours)
✓ Guarantee SGB IX compliance (§29-35 compliant)
✓ Generate audit-ready documentation
✓ Integrate with existing HR systems

Would you have 15 minutes this week for a quick demo of the calculator?

[Your name]
D-TECH | Personal Budget Calculator
```

**Create Demo Script** (3 min walkthrough):
1. Load example disabled worker profile
2. Enter 15 parameters
3. Show instant calculation
4. Display compliance checklist
5. Export to PDF for audit

### Afternoon (3 hours) - Execute Customer Outreach

**Target: Schedule 5 Discovery Calls**

**Where to Find Contacts** (use LinkedIn, Google, emails):

1. **HR Directors at Mid-Size Employers** (100-500 employees)
   - Target: Automotive, tech, logistics, retail
   - Search: "HR Director" + "Germany" on LinkedIn
   - Message: Personalized pitch (mention their company)

2. **Disability Employment Organizations**
   - Direct contacts: BAG (Bundesarbeitsgemeinschaft der Integrationsfachdienste)
   - Local integration services (Integrationsfachdienste)
   - Rehaträger (vocational rehabilitation providers)

3. **Government Agencies**
   - Integrationsämter (16 regional integration offices)
   - Arbeitsagentur (employment offices)
   - Rentenversicherung (pension insurance - handles rehab)

4. **HR Tech Companies**
   - Personio, BambooHR, ADP, SAP
   - Pitch: "Add our calculator as white-label module"

**Daily Outreach Schedule**:
- 10:00 AM: Send 5 cold emails
- 11:00 AM: Follow up on existing contacts
- 2:00 PM: Make 3 phone calls
- 3:00 PM: Schedule calls for next week

**Goal**: 5 discovery calls scheduled by Friday

**ACTION ITEMS FOR WEDNESDAY**:
- [ ] 1-page pitch created
- [ ] Email template written
- [ ] Demo script prepared
- [ ] 20+ target contacts identified
- [ ] 5+ cold outreach emails sent
- [ ] 2+ calls scheduled for next week

---

## Thursday: Technical Implementation - Day 1

### Morning (4 hours) - Core Calculation Engine

**What to Build** (from spec):

```python
# src/personal_budget_calculator/calculator.py

class BudgetCalculator:
    """
    SGB IX Personal Budget Calculator
    
    Implements formula from SGB IX §§29-35
    """
    
    def __init__(self, person_profile: PersonProfile):
        self.profile = person_profile
        self.sgb_ix_limits = self._load_sgb_ix_limits()
    
    def calculate_budget(self, 
                        base_allowance: float,
                        accommodation_needs: List[str],
                        work_schedule: WorkSchedule,
                        location: str) -> PersonalBudget:
        """
        Calculate personal budget per SGB IX requirements
        
        Returns: PersonalBudget with all calculated values
        """
        # 1. Validate inputs
        self._validate_inputs(base_allowance, accommodation_needs)
        
        # 2. Apply SGB IX limits
        base = self._apply_sgb_ix_limits(base_allowance, location)
        
        # 3. Calculate accommodations cost
        accommodations_cost = self._calculate_accommodations(accommodation_needs)
        
        # 4. Calculate support cost
        support_cost = self._calculate_support(work_schedule)
        
        # 5. Apply employer matching
        employer_contribution = self._employer_matching(base)
        
        # 6. Final budget calculation
        total_budget = base + accommodations_cost + support_cost - employer_contribution
        
        return PersonalBudget(
            base=base,
            accommodations_cost=accommodations_cost,
            support_cost=support_cost,
            employer_contribution=employer_contribution,
            total_budget=total_budget,
            compliance_notes=self._generate_compliance_notes()
        )
```

**Use Existing Code** (from repository):
- Reference: `01-PERSONAL-BUDGET-CALCULATOR/code/budget_calculator.py` (671 lines)
- Use as template, adapt to FastAPI
- Ensure all SGB IX compliance included

**Write Unit Tests** (from existing tests):
- Reference: `01-PERSONAL-BUDGET-CALCULATOR/tests/test_budget_calculator.py` (1,171 lines)
- Adapt tests to your implementation
- Target: 42 tests passing

**Goal for Thursday**: 
- Core calculation engine complete
- 20+ unit tests passing
- Code committed to develop branch

### Afternoon (2 hours) - Code Review & Documentation

- Peer review of core logic
- Document edge cases found
- Commit to GitHub with clear message

**ACTION ITEMS FOR THURSDAY**:
- [ ] Core calculator implementation complete
- [ ] 20+ unit tests passing
- [ ] Code committed to develop branch
- [ ] Team code review completed
- [ ] Edge cases documented

---

## Friday: MVP Status Check & Planning

### Morning (2 hours) - Team Standup + Review

**Friday Team Meeting Agenda**:
1. What was accomplished this week (20 min)
   - Dev setup complete ✓
   - Core calculator built ✓
   - 5 discovery calls scheduled ✓
   
2. What's next (10 min)
   - Input validators (Monday)
   - API endpoints (Tuesday)
   - Discovery call results (Friday)

3. Blockers/issues (10 min)
   - Any problems preventing progress?
   - Do we have all tools/access needed?

4. Next week priorities (10 min)
   - Input validators (high priority)
   - API layer (high priority)
   - Discovery calls + early customer feedback (critical)

### Afternoon (2 hours) - Plan Week 2

**Week 2 Tasks** (preliminary):
- Monday: Input validators + API validation layer
- Tuesday-Wednesday: REST API endpoints
- Thursday-Friday: Integration tests + documentation

**Update GitHub Project**:
- Move completed items to "Done"
- Prioritize Week 2 items
- Update estimates based on Week 1 learnings

### Quick Wins for Monday

Create checklist for Week 2:
- [ ] Input validators complete
- [ ] API endpoints live (locally)
- [ ] 2-3 discovery calls conducted
- [ ] First customer feedback incorporated
- [ ] Code quality checks passing (Black, Flake8)

**ACTION ITEMS FOR FRIDAY**:
- [ ] Team standup conducted
- [ ] Week 2 priorities defined
- [ ] GitHub project updated
- [ ] Blockers resolved
- [ ] Monday tasks assigned
- [ ] All Week 1 work documented

---

## Success Metrics - Week 1

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| **Development** | | | |
| - Dev environment setup | Complete | - | ⬜ |
| - GitHub CI/CD pipeline | Complete | - | ⬜ |
| - Core calculator built | 80% done | - | ⬜ |
| - Unit tests passing | 20+ | - | ⬜ |
| **Customer Development** | | | |
| - Target contacts identified | 20+ | - | ⬜ |
| - Discovery calls scheduled | 5+ | - | ⬜ |
| - Pitch collateral created | Done | - | ⬜ |
| **Team & Process** | | | |
| - Team trained on MVP plan | Done | - | ⬜ |
| - Project management setup | Done | - | ⬜ |
| - Weekly standup scheduled | Done | - | ⬜ |

---

## Daily Checklist

### Monday Checklist
- [ ] 7 AM: MVP module decision made
- [ ] 9 AM: Develop branch created
- [ ] 12 PM: Dev environment setup complete
- [ ] 3 PM: CI/CD pipeline working
- [ ] 5 PM: Development setup documented

### Tuesday Checklist
- [ ] 9 AM: Specification review complete
- [ ] 12 PM: Implementation checklist created
- [ ] 2 PM: GitHub project created with issues
- [ ] 4 PM: Team briefing on sprint backlog

### Wednesday Checklist
- [ ] 9 AM: Sales pitch created
- [ ] 11 AM: Demo script ready
- [ ] 1 PM: 20+ target contacts identified
- [ ] 3 PM: Outreach emails sent
- [ ] 5 PM: 5 discovery calls scheduled

### Thursday Checklist
- [ ] 9 AM: Core calculator implementation
- [ ] 12 PM: 20+ unit tests running
- [ ] 2 PM: Code review completed
- [ ] 4 PM: Committed to develop branch

### Friday Checklist
- [ ] 10 AM: Team standup completed
- [ ] 11 AM: Week 1 metrics reviewed
- [ ] 2 PM: Week 2 priorities set
- [ ] 4 PM: GitHub project updated
- [ ] 5 PM: All team members know Monday goals

---

## Risk Mitigation

**Risk: Specification is unclear**
- Mitigation: Weekly call with legal advisor (SGB IX expert)
- Contingency: Call existing customers for clarification

**Risk: Development takes longer than expected**
- Mitigation: Break core calculator into smaller pieces
- Contingency: Push API to Week 2, focus on accuracy first

**Risk: Can't find pilot customers this week**
- Mitigation: Reach out to BAG, Integrationsfachdienste directly
- Contingency: Offer free MVP access in exchange for feedback

**Risk: Team members not aligned on priorities**
- Mitigation: Written decision document (this plan!)
- Contingency: Daily 15-min standups

---

## Repository Updates This Week

Commit following to GitHub:

```
Week 1 Development Start
- Add development branch
- Add CI/CD pipeline (.github/workflows/)
- Add src/ directory structure
- Add development setup guide
- Add sprint backlog (GitHub Project)
- Add customer discovery materials
- Add Week 1 progress update
```

---

## Next Steps (Post-Week 1)

**By Friday End of Day**:
1. ✅ Core calculator 80% complete
2. ✅ 5+ discovery calls scheduled
3. ✅ Team aligned on Week 2 priorities
4. ✅ GitHub repo updated with progress

**By End of Week 2**:
1. ✅ Full MVP calculator complete
2. ✅ 2-3 discovery calls completed
3. ✅ First customer feedback collected
4. ✅ Pivot/adjust based on market feedback

**By End of Month 1**:
1. ✅ MVP live on staging
2. ✅ 1 pilot customer using calculator
3. ✅ Initial ROI metrics calculated
4. ✅ Decide: Job Carving AI development starts

---

**THIS IS YOUR WEEK 1. LET'S GO! 🚀**

Print this plan. Share with team. Execute daily.

Report back: Status at end of Friday.

---

Document Control
- Created: 2024-12-06
- Owner: D-TECH Execution Team
- Status: ACTIVE / Week 1 Blueprint
- Review: Daily (stand-up), Weekly (Friday reflection)

