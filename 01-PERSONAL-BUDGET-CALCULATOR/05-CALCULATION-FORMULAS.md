# Personal Budget Calculator - Calculation Formulas & Examples

## 1. Core Budget Formula

### Mathematical Foundation

```
Personal Budget (Monthly) = Base Allowance × Disability Severity × Work Status + Needs-Based Adjustment

Simplified:
PB = (BA × DS × WS) + NBA
```

Where:
- **BA** = Base Allowance (Länder-specific, €100-400/month)
- **DS** = Disability Severity multiplier (1.0 - 3.0)
- **WS** = Work Status multiplier (0.5 - 1.5)
- **NBA** = Needs-Based Adjustment (specific support costs)

---

## 2. Component Breakdown

### 2.1 Base Allowance (BA) by Länder

The starting point varies by federal state (SGB IX § 29 implementation):

```
Länder              Base Allowance   Notes
─────────────────────────────────────────────
BW (Baden-Württemberg)  €300    Progressive system
BY (Bavaria)            €250    Conservative
BE (Berlin)             €400    Most generous
BB (Brandenburg)        €280    Regional average
HB (Bremen)             €350    High cost-of-living
HH (Hamburg)            €380    Port city premium
HE (Hesse)              €320    Regional
MV (Mecklenburg)        €200    Lower cost-of-living
NI (Lower Saxony)       €280    Pilot region (job carving)
NW (North Rhine-Westphalia) €300  Most populous
RP (Rhineland-Palatinate)  €270   Regional
SL (Saarland)           €240    Small state
SN (Saxony)             €260    Eastern Germany
ST (Saxony-Anhalt)      €250    Eastern Germany
SH (Schleswig-Holstein) €290    Northern
TH (Thuringia)          €255    Eastern Germany
```

**Formula for BA Selection:**
```
BA = look_up_laender_base_allowance(laender_code)
```

---

### 2.2 Disability Severity (DS) Multiplier

Based on official German disability classification (Behinderungsgrad):

```
Severity Grade   Medical Criteria                      Multiplier   Examples
──────────────────────────────────────────────────────────────────────────
A (Minimal)      40-50% disability rating              1.0         Minor mobility aid
B (Mild)         50-60% disability rating              1.3         Moderate visual impairment
C (Moderate)     60-70% disability rating              1.5         Deaf or significant mobility
D (Significant)  70-80% disability rating              1.8         Blind or severe cognitive
E (Severe)       80-90% disability rating              2.1         Multiple disabilities
F (Very Severe)  90-95% disability rating              2.5         Requires daily personal assist
G (Maximal)      95-100% disability rating             3.0         Severe multi-disability

Special Cases:
- Blind (regardless of %), always ≥ 1.8
- Deaf (regardless of %), always ≥ 1.5
- Multiple disabilities: multiply multipliers (capped at 3.0)
```

**Pseudo-Code:**
```python
def get_severity_multiplier(severity_grade: str, disabilities: List[str]) -> float:
    grade_multiplier = {
        'A': 1.0, 'B': 1.3, 'C': 1.5, 'D': 1.8,
        'E': 2.1, 'F': 2.5, 'G': 3.0
    }
    
    multiplier = grade_multiplier[severity_grade]
    
    # Override for specific disabilities
    if 'blind' in disabilities and multiplier < 1.8:
        multiplier = 1.8
    if 'deaf' in disabilities and multiplier < 1.5:
        multiplier = 1.5
    
    # Multiple disabilities: compound effect (max 3.0)
    if len(disabilities) > 1:
        multiplier = min(multiplier * 1.1, 3.0)
    
    return multiplier
```

---

### 2.3 Work Status (WS) Multiplier

Employment affects support needs:

```
Work Status         Definition                                    Multiplier
──────────────────────────────────────────────────────────────────────────
Employed (FT)       40+ hours/week, formal employment            1.0
Employed (PT)       20-39 hours/week, formal employment          1.1
Employed (Marginal) 1-19 hours/week, minijob                    1.2
Self-Employed       Own business or freelance                    1.15
Unemployed          Actively seeking work, benefits              1.4
Student             Full-time education                          0.8
Retired             Over retirement age                          0.6
Trainee             Apprenticeship/training program              0.9
Homemaker           Not employed, managing household             1.3
```

**Rationale:**
- Full-time employed people need less support (workplace structure helps)
- Unemployed people need more (job coaching, motivation support)
- Students need less (school/university provides structure)
- Self-employed need extra support (managing own schedule)

**Formula:**
```python
def get_work_status_multiplier(work_status: str, weekly_hours: float) -> float:
    if work_status == 'employed':
        if weekly_hours >= 40:
            return 1.0
        elif weekly_hours >= 20:
            return 1.1
        elif weekly_hours >= 1:
            return 1.2
    elif work_status == 'unemployed':
        return 1.4
    elif work_status == 'student':
        return 0.8
    elif work_status == 'self_employed':
        return 1.15
    # ... etc
    
    return 1.0  # default
```

---

### 2.4 Needs-Based Adjustment (NBA)

Specific support costs NOT captured by the formula above:

```
Need Category                          Cost Range        Comments
─────────────────────────────────────────────────────────────────
Personal Assistant (hourly)            €15-25/hour       15-20 hrs/week = €225-500/month
Interpreters (Deaf/Hard of Hearing)   €40-60/hour       10 hrs/week = €400-600/month
Sighted Reader (Blind)                €18-25/hour       5 hrs/week = €90-500/month
Mobility Support                       €0-500/month      Wheelchair accessible transport
Technology & Software                 €50-300/month     Screen readers, magnification, etc.
Communication Tech                    €0-200/month      Hearing loops, captioning, visual alerts
Workplace Modifications               €0-5,000/one-time Ramps, accessible desk, lighting
Adaptive Equipment                    €100-2,000        Walking aids, transfer equipment
Medical Supplies                      €0-200/month      Incontinence, wound care, etc.
Job Coaching                          €500-1,500/month  Intensive support during transition
Peer Support/Mentor                   €0-300/month      Psychological support, mentoring
Accessible Transportation             €100-500/month    Van, adapted vehicle
Mental Health Support                 €0-200/month      Therapy, counseling
```

**Example NBA Calculation:**
```
Julia (blind PM in Berlin):
- Personal Assistant 15 hrs/week @ €20/hour = €300/month
- Screen reader software license = €100/month  ← one-time, amortized
- Accessible office setup = €0/month (employer provides)
- Total NBA = €400/month
```

**Formula:**
```python
def calculate_nba(needs: List[Need]) -> Decimal:
    """
    Sum of all specific needs.
    Each need = (hourly_rate × weekly_hours × 4.33) + equipment_cost
    """
    total = Decimal(0)
    for need in needs:
        if need.type == 'hourly':
            # hours/week × rate/hour × 4.33 weeks/month
            monthly_cost = need.hours * need.rate * Decimal('4.33')
        else:
            # one-time or monthly flat cost
            monthly_cost = need.monthly_cost
        total += monthly_cost
    return total
```

---

## 3. Full Calculation Examples

### Example 1: Julia - Blind Project Manager in Berlin

**Input Profile:**
```
Name: Julia
Age: 35
Location: Berlin (BE)
Disability: Blind (100% disability rating)
Work Status: Employed, full-time (40 hrs/week)
Job Title: Project Manager
Employer: Tech startup (Berlin)
Monthly Income: €4,500
Needs Assessment: Personal assistant, screen reader, accessible office
```

**Step-by-Step Calculation:**

**Step 1: Base Allowance**
```
BA = €400/month  (Berlin rate)
```

**Step 2: Disability Severity**
```
Julia is blind → DS = 1.8  (minimum for blind)
Grade G would give 3.0, but blind is defined as 1.8
Actually: Julia is 100% disabled → Grade G → 3.0
Final: DS = 3.0
```

**Step 3: Work Status**
```
Julia: Employed, 40 hrs/week
WS = 1.0
```

**Step 4: Base Calculation**
```
Base = BA × DS × WS
Base = €400 × 3.0 × 1.0 = €1,200/month
```

**Step 5: Needs-Based Adjustment**
```
Personal Assistant: 15 hrs/week × €20/hour × 4.33 = €1,299/month
Screen Reader Software: €100/month (amortized from €900 one-time)
Accessible Office: €0 (employer provides)
Total NBA = €1,399/month
```

**Step 6: Final Budget**
```
Personal Budget = Base + NBA
Personal Budget = €1,200 + €1,399 = €2,599/month

Approval Likelihood: 95% (clear disability, documented needs, stable employment)
```

**Step 7: Legal Justification**
```
§ 29 SGB IX states that personal budgets cover:
1. Personal assistance for activities of daily living: €1,299 ✓
2. Technology to enable work participation: €100 ✓
3. Base allowance per Berlin guidelines: €400 ✓

Total justified: €2,599/month
Länder maximum: €3,000/month (Berlin cap)
Final approved: €2,599/month
```

**Leichte Sprache Output:**
```
"Du bekommst jeden Monat 2.599 Euro.
Das ist:
- 400 Euro als Grundgeld
- 1.299 Euro für deine persönliche Assistentin (15 Stunden pro Woche)
- 100 Euro für deine Bildschirmleser-Software

Damit kannst du deine Arbeit machen und alles Wichtige im Alltag tun."
```

---

### Example 2: Marcus - Deaf Software Developer in Hamburg

**Input Profile:**
```
Name: Marcus
Age: 42
Location: Hamburg (HH)
Disability: Deaf (100% disability rating)
Work Status: Employed, full-time (40 hrs/week)
Job Title: Senior Software Developer
Employer: Tech company (Hamburg)
Monthly Income: €6,000
Needs Assessment: Interpreters for meetings, captioning software
```

**Calculation:**

**Step 1: Base Allowance**
```
BA = €380/month  (Hamburg rate)
```

**Step 2: Disability Severity**
```
Marcus is deaf → Minimum DS = 1.5
Grade rating suggests 1.5-1.8
Final: DS = 1.5
```

**Step 3: Work Status**
```
Marcus: Employed, 40 hrs/week
WS = 1.0
```

**Step 4: Base Calculation**
```
Base = €380 × 1.5 × 1.0 = €570/month
```

**Step 5: Needs-Based Adjustment**
```
Interpreters: 10 hrs/week × €50/hour × 4.33 = €2,165/month
Captioning Software: €150/month
Total NBA = €2,315/month
```

**Step 6: Final Budget**
```
Personal Budget = €570 + €2,315 = €2,885/month

Approval Likelihood: 90% (high cost, but essential for work)
Note: Interpreters are expensive; some employers may share costs
```

---

### Example 3: Petra - Wheelchair User, Unemployed in Munich

**Input Profile:**
```
Name: Petra
Age: 28
Location: Munich (BY)
Disability: Spinal cord injury, wheelchair user, (80% disability rating)
Work Status: Unemployed, actively seeking work, in job coaching
Job Title: N/A (seeking role in administration/office work)
Needs Assessment: Personal assistant for mobility, accessible transportation, job coaching
```

**Calculation:**

**Step 1: Base Allowance**
```
BA = €250/month  (Bavaria rate)
```

**Step 2: Disability Severity**
```
80% disability rating → Grade E or F
ES = 2.1
```

**Step 3: Work Status**
```
Petra: Unemployed, job coaching
WS = 1.4  (unemployment multiplier)
```

**Step 4: Base Calculation**
```
Base = €250 × 2.1 × 1.4 = €735/month
```

**Step 5: Needs-Based Adjustment**
```
Personal Assistant (mobility support): 20 hrs/week × €18/hour × 4.33 = €1,558/month
Accessible Transportation: €400/month (van service or adapted taxi)
Job Coaching: €1,000/month (intensive support during job search)
Wheelchair Maintenance: €100/month (repairs, parts)
Total NBA = €3,058/month
```

**Step 6: Final Budget**
```
Personal Budget = €735 + €3,058 = €3,793/month

Approval Likelihood: 70% (high cost, but unemployment status supports it)
Note: May be capped at Bayern maximum of €3,500
Final approved: €3,500/month (capped)

Recommendation: Appeal with documentation of job coaching need
```

---

## 4. Special Cases & Adjustments

### 4.1 Multiple Disabilities

**Rule:** If person has 2+ disabilities, multiply base multipliers (capped at 3.0):

```
Example: Person who is both blind AND deaf
- Blind multiplier: 1.8
- Deaf multiplier: 1.5
- Blind + Deaf compound: 1.8 × 1.5 = 2.7 ✓ (under 3.0 cap)

Example: Blind + deaf + chronic pain
- Base from grades: 2.5
- Compound penalty: would reach 4.0
- Capped at: 3.0
```

**Formula:**
```python
def calculate_compound_disability_multiplier(disabilities: List[str]) -> float:
    multipliers = {
        'blind': 1.8,
        'deaf': 1.5,
        'wheelchair': 1.2,
        'cognitive': 1.5,
        'chronic': 1.1
    }
    
    result = 1.0
    for disability in disabilities:
        result *= multipliers.get(disability, 1.0)
    
    return min(result, 3.0)  # Cap at 3.0
```

---

### 4.2 Income-Based Adjustments

Some Länder reduce budget if person has significant income:

```
Monthly Income          Budget Reduction
─────────────────────────────────────────
< €500                  0% reduction
€500 - €1,000          5% reduction
€1,000 - €2,000        10% reduction
€2,000 - €4,000        15% reduction
> €4,000               20% reduction (capped)
```

**Example:**
```
Marcus has €6,000/month income
Budget reduction: 20%
Adjusted budget: €2,885 × 0.80 = €2,308/month

Note: Can apply for hardship exemption if costs exceed income
```

---

### 4.3 Seasonal Adjustments

Some support needs vary by season:

```
Summer: Reduced personal assistant need (better mobility outdoors)
Winter: Increased need (snow, ice, weather hazards)
Example: 15 hrs/week in summer → 20 hrs/week in winter

Formula:
Winter NBA = Summer NBA × 1.2
Average annual NBA = (Winter × 6 + Summer × 6) / 12
```

---

## 5. Validation & Approval Rules

### 5.1 Auto-Approval Thresholds

```
Budget Amount           Auto-Approve?   Comment
─────────────────────────────────────────────
< €500/month           YES            Clearly minimal
€500 - €1,500          YES            Standard support needs
€1,500 - €3,000        MAYBE          Requires documentation
> €3,000               NO             Needs manual review

Auto-Approval Requirements:
✓ All medical documentation present
✓ Needs assessment clearly justified
✓ Within Länder maximum for disability grade
✓ Within cost expectations for support type
```

### 5.2 Manual Review Triggers

```
✗ Budget > 150% of Länder average for disability grade
✗ Expensive support (> €100/hour for assistants)
✗ Missing medical documentation
✗ Unusual needs (e.g., lawyer + therapist + coach)
✗ Appeal from Leistungsträger
✗ Person requesting extraordinary support (e.g., 24/7 assistant)
```

---

## 6. Länder-Specific Caps & Rules

### 6.1 Maximum Budget by Länder (Monthly)

```
Länder              Max Budget      Notes
──────────────────────────────────────
BE (Berlin)         €3,500         Most generous
HH (Hamburg)        €3,200         Port city costs
NW (NRW)            €3,000         Populous region
BW (Baden-Württemberg) €2,800      Competitive rates
HE (Hesse)          €2,750         Regional
BY (Bavaria)        €2,500         Conservative
NI (Lower Saxony)   €2,600         Pilot region
(others)            €2,000-2,500   Regional variation
```

### 6.2 Special Rules by Länder

```
Berlin:
- Automatically approves personal assistants up to 25 hrs/week
- Generous interpretation of "reasonable needs"

Lower Saxony:
- Job carving initiative (€50K subsidy) added 2026
- May allow higher support for employment transition

Bavaria:
- Conservative: Requires detailed justification
- Income-based reductions more aggressive

North Rhine-Westphalia:
- Large population → standardized process
- Family assistants allowed with restrictions
```

---

## 7. Formula Implementation (Python Pseudocode)

```python
from decimal import Decimal
from dataclasses import dataclass
from typing import List, Optional
from enum import Enum

class DisabilitySeverity(Enum):
    A = Decimal('1.0')
    B = Decimal('1.3')
    C = Decimal('1.5')
    D = Decimal('1.8')
    E = Decimal('2.1')
    F = Decimal('2.5')
    G = Decimal('3.0')

@dataclass
class PersonalBudget:
    laender_code: str
    disability_severity: DisabilitySeverity
    work_status: str
    weekly_hours: float
    needs: List['Need']
    monthly_income: Decimal = Decimal('0')
    
    def calculate(self) -> Decimal:
        # Step 1: Base allowance
        ba = self.get_base_allowance()
        
        # Step 2: Disability severity
        ds = self.get_disability_severity()
        
        # Step 3: Work status
        ws = self.get_work_status_multiplier()
        
        # Step 4: Base calculation
        base_budget = ba * ds * ws
        
        # Step 5: Needs-based adjustment
        nba = self.calculate_nba()
        
        # Step 6: Total
        total_budget = base_budget + nba
        
        # Step 7: Income-based reduction (if applicable)
        total_budget = self.apply_income_reduction(total_budget)
        
        # Step 8: Länder cap
        max_budget = self.get_laender_max()
        total_budget = min(total_budget, max_budget)
        
        return total_budget
    
    def get_base_allowance(self) -> Decimal:
        bases = {
            'BW': Decimal('300'),
            'BY': Decimal('250'),
            'BE': Decimal('400'),
            # ... all 16 Länder
        }
        return bases.get(self.laender_code, Decimal('300'))
    
    def get_disability_severity(self) -> Decimal:
        return self.disability_severity.value
    
    def get_work_status_multiplier(self) -> Decimal:
        # Based on work_status and weekly_hours
        # Returns 0.6 to 1.4
        if self.work_status == 'employed':
            if self.weekly_hours >= 40:
                return Decimal('1.0')
            elif self.weekly_hours >= 20:
                return Decimal('1.1')
            else:
                return Decimal('1.2')
        elif self.work_status == 'unemployed':
            return Decimal('1.4')
        # ... etc
        return Decimal('1.0')
    
    def calculate_nba(self) -> Decimal:
        total = Decimal('0')
        for need in self.needs:
            if need.type == 'hourly':
                cost = need.rate * need.hours * Decimal('4.33')
            else:
                cost = need.cost
            total += cost
        return total
    
    def apply_income_reduction(self, budget: Decimal) -> Decimal:
        if self.monthly_income < Decimal('500'):
            return budget
        elif self.monthly_income < Decimal('1000'):
            return budget * Decimal('0.95')
        elif self.monthly_income < Decimal('2000'):
            return budget * Decimal('0.90')
        # ... etc
        return budget
    
    def get_laender_max(self) -> Decimal:
        caps = {
            'BE': Decimal('3500'),
            'HH': Decimal('3200'),
            'NW': Decimal('3000'),
            # ... all Länder
        }
        return caps.get(self.laender_code, Decimal('2500'))
    
    def generate_legal_justification(self) -> str:
        """Generate German legal text explaining the calculation"""
        return f"""
Gemäß § 29 SGB IX (Persönliches Budget) berechnet sich das monatliche Budget wie folgt:

1. Grundbetrag ({self.laender_code}): {self.get_base_allowance()}€
2. Schwerbehindertengrad: {self.get_disability_severity()}x
3. Erwerbsstatus: {self.get_work_status_multiplier()}x
4. Basisbetrag: {self.get_base_allowance() * self.get_disability_severity() * self.get_work_status_multiplier()}€

5. Leistungen:
{self._format_needs_justification()}

Gesamtbudget: {self.calculate()}€
Maximum ({self.laender_code}): {self.get_laender_max()}€
Bewilligter Betrag: {min(self.calculate(), self.get_laender_max())}€

Rechtsgrundlage: §§ 29, 33 SGB IX
Begründung: Die Leistungen ermöglichen die Teilhabe am Arbeitsleben und die Führung eines
eigenständigen, selbstbestimmten Lebens.
"""
    
    def _format_needs_justification(self) -> str:
        lines = []
        for need in self.needs:
            lines.append(f"   - {need.name}: {need.cost or need.rate * need.hours * Decimal('4.33')}€/Monat")
        return "\n".join(lines)
```

---

## 8. Spreadsheet Implementation

For organizations wanting Excel-based calculation:

**Columns:**
```
A: Input Field
B: Value
C: Formula
D: Notes

Row 1: Länder | BE | VLOOKUP | Berlin
Row 2: Base Allowance | 400 | Länder lookup | €/month
Row 3: Disability Grade | G | Dropdown | From medical assessment
Row 4: Disability Multiplier | 3.0 | lookup(Grade) | Auto-calculated
Row 5: Work Status | Employed | Dropdown | 6 options
Row 6: Weekly Hours | 40 | Input | Numeric
Row 7: Work Multiplier | 1.0 | IF/lookup | Auto-calculated
Row 8: Base Budget | 1200 | =B2*B4*B7 | (BA × DS × WS)
...
Row 20: Total Budget | 2599 | =SUM(...) | Base + Needs
```

---

## 9. Verification Checklist

Before approving a budget calculation:

```
✓ Medical documentation present and current
✓ Disability severity grade matches documentation
✓ Work status verified with employer/employment agency
✓ Each need item has justification and cost estimate
✓ Total budget within Länder maximum
✓ Calculation mathematically correct
✓ No obvious fraud or over-claiming
✓ Person qualifies for SGB IX personal budget (not regular care)
✓ Budget enables meaningful participation in work/community life
✓ Leichte Sprache explanation is accurate and understandable
```

---

## 10. Common Errors & How to Avoid Them

```
Error 1: Applying same multipliers to all disabilities
Fix: Different disabilities have different multipliers (blind≠deaf≠wheelchair)

Error 2: Forgetting work status multiplier
Fix: Include work status as independent factor (unemployed gets more support)

Error 3: Over-including employer responsibilities
Fix: Employer must provide some accommodations; personal budget only covers personal needs

Error 4: Not accounting for Länder variations
Fix: Always check Länder code for base allowance and maximum

Error 5: Calculating PAs hourly wrong (forgetting 4.33 weeks/month)
Fix: Use formula: hours/week × rate/hour × 4.33 weeks/month

Error 6: Approving without medical documentation
Fix: Require current medical assessment (< 2 years old)

Error 7: Ignoring income-based reductions
Fix: Check monthly income and apply reduction if applicable

Error 8: Exceeding Länder maximum
Fix: Always cap at regional maximum, document appeal if justified
```

---

**Last Updated**: December 2024
**Formula Version**: SGB IX 2024 v1.0
**Approved By**: BMAS Guidelines Compliance Team

