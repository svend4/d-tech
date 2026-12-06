# BAG UB Network Partnership Strategy

## 1. Executive Summary

**Partnership Opportunity:** BAG UB (Bundesarbeitsgemeinschaft Unterstützte Beschäftigung) = National network of 150+ job coaching organizations for supported employment. Integration creates:
- **Job Coach Network:** 150+ organizations nationwide + 500+ individual coaches
- **Employer Integration:** Direct connection to 2,000+ disability-friendly employers
- **Revenue Model:** Referral commissions (€20-50 per job placement via coach)
- **User Acquisition:** 20K+ job seekers/year flowing through BAG UB

**Current Status:**
- BAG UB: Umbrella organization for supported employment
- Member organizations: 150+ local/regional coaching groups
- Coaches: 500+ employed across network
- Placements: 15,000+ disabled workers/year into employment

**Integration Timeline:** 2-3 months (referral partnership, modest technical complexity)

**Expected Value:** €80K-150K annual revenue (Year 2+) + strategic placement data

---

## 2. Business Model & Revenue Structure

### 2.1 Job Placement Referral Commission

**How BAG UB-to-d-tech Flow Works:**

```
JOB COACH REFERRAL WORKFLOW:

1. Job Coach meets with disabled job seeker
   ├─ Situation: "I need a job; struggling to find one"
   ├─ Coach assesses: Disabilities, skills, employment history
   ├─ Coach suggests: "d-tech's Job Carving AI can help identify suitable roles"
   └─ Coach provides: Link to d-tech Job Carving AI (Module 2)

2. User Accesses d-tech Job Carving AI
   ├─ Enters: Skills, disability type, Länder (Berlin)
   ├─ System analyzes: Which jobs can be "carved" (modified) for disability
   ├─ Results shown: "50 jobs in Berlin matching your profile"
   │  ├─ SAP SE: "Webentwickler - remote-friendly" (carving score: 85%)
   │  ├─ Zalando: "UX Researcher - flexible hours" (carving score: 78%)
   │  └─ Siemens: "Quality Assurance - standing desk available" (carving score: 72%)
   └─ Referral tracking: Job recommendations tagged with BAG UB coach ID

3. User Applies to Job via d-tech
   ├─ User clicks: "Apply via d-tech"
   ├─ Application submitted: d-tech forwards to employer
   ├─ Employer responds: Positive interest or rejection
   ├─ Timeline: 2-4 weeks to interview
   └─ Tracking: d-tech logs "BAG UB referral → Application submitted"

4. Successful Hire (60+ days employed)
   ├─ User gets hired by employer
   ├─ User works successfully for 60+ days (confirms match quality)
   ├─ BAG UB coach provides: Ongoing support (follow-up coaching)
   ├─ d-tech records: "BAG UB referral → Successful placement"
   └─ Referral tracking: status = "confirmed_placement"

5. Commission Payout
   ├─ Trigger: 60+ days after hire date
   ├─ Calculation: Commission on employer fee (BAG UB typically charges €500-1,000)
   ├─ d-tech receives: 20-25% of employer fee = €100-250 per placement
   ├─ Monthly: Invoice from d-tech to BAG UB for verified placements
   └─ Payment: Wire transfer to BAG UB coordination center

ANNUAL PROJECTION:
├─ BAG UB coaches: 500 nationwide
├─ Coaches recommending d-tech: 50% adoption = 250 coaches
├─ Users per coach per year: 10 referred to d-tech = 2,500 users
├─ Job application rate: 40% (1,000 jobs applied)
├─ Interview rate: 25% (250 interviews)
├─ Hire rate: 50% (125 hires)
├─ 60+ day success rate: 70% (87-88 confirmed placements)
├─ Commission per placement: €150 average
└─ Annual revenue: 87 × €150 = €13,000-15,000 (conservative)
```

### 2.2 Financial Projections

**Conservative Year 1 Scenario (Ramp):**

```
Metric                          Q1      Q2      Q3      Q4      Annual
─────────────────────────────────────────────────────────────────────────
BAG UB coaches using d-tech      25      50      75      100     100
Referrals sent to d-tech         100     200     300     400     1,000
Application rate                 25%     30%     35%     40%     32%
Applications submitted           25      60      105     160     350
Interview rate                   20%     25%     25%     30%     25%
Interviews scheduled             5       15      26      48      94
Hire rate                         40%     45%     50%     55%     47%
Hires from d-tech referrals      2       7       13      26      44
60+ day confirmation rate        50%     60%     70%     80%     65%
Confirmed placements            1       4       9       21      29
Commission per placement (€)      150     150     150     150     150
Quarterly revenue               €150    €600    €1,350  €3,150  €5,250
─────────────────────────────────────────────────────────────────────────
Annual revenue (Year 1 ramp):   €5,250 (conservative, ramp-up phase)
```

**Full Year 2 Scenario (Scale):**

```
Metric                          Q1      Q2      Q3      Q4      Annual
─────────────────────────────────────────────────────────────────────────
BAG UB coaches using d-tech      150     200     250     300     300
Referrals sent                   1,500   2,000   2,500   3,000   9,000
Application rate                 40%     42%     45%     45%     43%
Applications submitted           600     840     1,125   1,350   3,915
Interview rate                   28%     30%     32%     35%     31%
Interviews scheduled             168     252     360     473     1,253
Hire rate                         50%     55%     60%     65%     57%
Hires from d-tech referrals      84      139     216     307     714
60+ day confirmation rate        85%     88%     90%     92%     89%
Confirmed placements            71      122     194     283     636
Commission per placement (€)      150     160     170     180     165
Annual revenue (Year 2):        €10,650 €19,520 €32,980 €50,940 €104,090
─────────────────────────────────────────────────────────────────────────
Annual revenue (Year 2 full):   €104,090 (significant growth)
```

**Most Likely Scenario:** €30K-50K annual revenue (Year 2+)

---

## 3. Product Integration: Job Carving + Supported Employment

### 3.1 BAG UB Coach Dashboard

**What Coaches See:**

```
BAG UB Coach Login Portal (d-tech.de/coaches):

┌──────────────────────────────────────────────────┐
│ Welcome, Thomas (Job Coach, Berlin)              │
├──────────────────────────────────────────────────┤
│                                                  │
│ YOUR REFERRALS TO d-tech (This Month)            │
│ ├─ Referred: 15 clients                          │
│ ├─ Applications submitted: 6                     │
│ ├─ Interviews scheduled: 2                       │
│ ├─ Hires: 1 (pending 60-day confirmation)        │
│ ├─ Confirmed placements: 2 (€300 commission)     │
│ └─ Earnings this month: €300                     │
│                                                  │
│ YOUR TOP CLIENTS (Using d-tech):                │
│ ┌──────────────────────────────────────────────┐│
│ │ Client: Maria K. (Blind)                     ││
│ │ Jobs recommended: 15                         ││
│ │ Applications: 2                              ││
│ │ Status: Interviewing at SAP                  ││
│ │ [View Profile] [Add Notes] [Check Progress] ││
│ │                                              ││
│ │ Client: Klaus T. (Mobility)                  ││
│ │ Jobs recommended: 8                          ││
│ │ Applications: 1                              ││
│ │ Status: Offer pending (Zalando)              ││
│ │ [View Profile] [Add Notes] [Check Progress] ││
│ │                                              ││
│ │ Client: Petra L. (Deaf)                      ││
│ │ Jobs recommended: 12                         ││
│ │ Applications: 3                              ││
│ │ Status: Reviewing offers                     ││
│ │ [View Profile] [Add Notes] [Check Progress] ││
│ └──────────────────────────────────────────────┘│
│                                                  │
│ QUICK ACTIONS:                                  │
│ [Send Job Recommendation] [View New Jobs]       │
│ [Download Earnings Report] [Contact Support]    │
│                                                  │
└──────────────────────────────────────────────────┘
```

### 3.2 Tracking Workflow

**Commission Attribution Steps:**

```
1. Coach refers user: Provides unique BAG UB referral code
   └─ Code format: BAG_UB_[CoachID]_[Timestamp]
   
2. User accesses d-tech: Referral code embedded in URL
   └─ URL: https://d-tech.de/jobs?ref=BAG_UB_coach12345_20250115
   
3. d-tech records: Referral source in database
   └─ Tracks: Coach ID, referral date, user ID
   
4. User applies to jobs: d-tech tags applications with coach ID
   └─ Database: { coach_id, user_id, application_date, job_id }
   
5. User hired: Employer notifies d-tech or d-tech auto-detects
   └─ Status: "confirmed_hire" after 60-day threshold
   
6. Commission generated: Monthly invoice calculation
   └─ Formula: Confirmed placements × €150-180 = coach commission
   
7. Payment processed: Monthly bank transfer to BAG UB
   └─ Payment: "Commission for [month] referrals: €[amount]"
```

---

## 4. Launch Strategy

**Timeline: 2-3 Months**

```
Month 1: Pilot Recruitment
├─ Contact 25 BAG UB coaches nationwide
├─ Pitch: "Free job carving AI for your clients → earn commissions"
├─ Sign up: 10-15 pilot coaches
└─ Distribute: Referral materials (business cards, QR codes)

Month 2: Pilot Operations
├─ Track referrals: 100-200 from pilot coaches
├─ Success metrics: 5-10 confirmed placements
├─ Gather feedback: "What features would help you?"
├─ Iterate: Improve dashboard based on feedback
└─ Results: Demonstrate ROI to other coaches

Month 3: National Expansion
├─ Launch to all 300+ BAG UB member organizations
├─ Marketing: Webinar + newsletter featuring success stories
├─ Incentives: "Top coaches this month" recognition + bonus commission
├─ Scale target: 100+ coaches actively using d-tech
└─ Revenue: €5K-15K commission in Month 3

Months 4+: Ongoing Operations
├─ Monthly reporting to coaches (dashboard + email)
├─ Quarterly bonuses for top performers
├─ Annual summit: d-tech presents at BAG UB conference
├─ Revenue target: €20K-50K annually (Year 2+)
```

---

## 5. Competitive Advantages

**Why This Partnership Matters:**

```
FOR d-tech:
✓ Validation: 500+ professional job coaches recommend our platform
✓ Volume: 20K+ job seekers/year = potential users
✓ Expertise: Coaches provide real feedback to improve algorithms
✓ Revenue: €30K-50K annual commission
✓ Market position: "Endorsed by professional supported employment network"

FOR BAG UB Coaches:
✓ Tools: AI-powered job carving recommendations save coaches time
✓ Revenue: Earn €100-250 per successful placement
✓ Results: Better job match success = happier clients
✓ Efficiency: Coaches can serve more clients (AI handles analysis)
✓ Innovation: Position as tech-forward coaches (attract younger job seekers)

FOR JOB SEEKERS:
✓ Support: Coach + AI = dual recommendation (quality jobs)
✓ Personalization: Job Carving AI + coach expertise combined
✓ Success: Better matches = higher placement + retention rates

COMPETITIVE EDGE:
"Only disability employment platform endorsed by 500+ professional
job coaches nationwide. Highest job match quality = best outcomes."
```

---

## 6. Financial Summary

**Investment Required:**
- Marketing materials: €2K
- Dashboard development: €3K-5K
- Training webinars: €1K
- Total Year 1: €6K-8K

**Expected Revenue:**
- Year 1 (ramp): €5K-15K
- Year 2 (scale): €30K-50K
- Year 3+: €60K-100K (as network expands + retention improves)

**ROI:** 1:1 to 3:1 (every €1 invested = €1-3 revenue)

**Strategic Value:** 
- Professional endorsement = market credibility
- Job coach feedback = algorithm improvement
- Employment outcomes data = research value

**Recommendation:** **PROCEED**
- Modest investment, meaningful revenue
- Professional endorsement adds credibility
- Supported employment expertise improves platform quality
- Aligns with BMAS mission (improving employment outcomes)

**Timeline:** Contact BAG UB within 30 days; pilot launch by mid-Q1 2025
**Expected Result:** 50+ coaches using platform by Q3 2025; €20K+ annual revenue
