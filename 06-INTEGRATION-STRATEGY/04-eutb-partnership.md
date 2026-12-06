# EUTB Referral Partnership Strategy

## 1. Executive Summary

**Partnership Opportunity:** EUTB (Ergänzende Unabhängige Teilhabeberatung) = 200+ free disability counseling centers across Germany, funded by BMAS. Integration creates:
- **Local Network Access:** 200+ physical locations for user support + referrals
- **Trust Amplification:** Government-endorsed counselors recommend d-tech
- **Revenue Model:** Referral commissions (€5-10 per successful user brought from EUTB)
- **User Acquisition:** 50K+ EUTB users annually could flow to d-tech

**Current Status:**
- EUTB network: 1,200+ counselors; 200+ centers; 50K+ users/year
- Budget: €12M annually (BMAS funded)
- Authority: Peer-led, independent counseling (high trust)
- Coverage: Every major city; rural areas via mobile counseling

**Integration Timeline:** 2-3 months (referral partnership, low technical complexity)

**Expected Value:** €50K-100K annual user acquisition value

---

## 2. Business Model & Revenue Structure

### 2.1 Referral Commission Model

**How Referrals Work:**

```
EUTB Counselor-to-d-tech Flow:

1. EUTB Counselor meets with user
   ├─ User: "I want to know about disability employment options"
   ├─ Counselor discusses: Personal budgets, accommodations, job search
   └─ Counselor suggests: "d-tech has a free calculator to explore budgets"

2. EUTB Provides Referral
   ├─ Gives user: QR code linking to d-tech platform
   ├─ OR: Printed card: "d-tech Personal Budget Calculator - Free"
   ├─ Referral tracking: QR includes EUTB center ID + counselor ID
   └─ Counselor notes: "Referred user to d-tech for budget exploration"

3. User Accesses d-tech
   ├─ Scans QR code or enters promo code (e.g., "EUTB_Berlin_12345")
   ├─ System logs: Referral source = "EUTB Berlin Center"
   ├─ User completes: Personal Budget Calculator
   └─ User may: Continue to other modules (Job Carving, Appeals, etc.)

4. Revenue Recognition
   ├─ User completes meaningful action (e.g., "Downloaded budget recommendation")
   ├─ d-tech records: "EUTB referral converted → User ID 4521"
   ├─ Monthly: d-tech counts conversions by EUTB center
   ├─ Commission: €5-10 per converted referral
   └─ Payment: Monthly invoice from d-tech to EUTB-Verbund

MONTHLY EXAMPLE:
├─ EUTB centers sent 500 d-tech referrals in January
├─ Conversion rate: 20% (100 users completed calculator)
├─ Commission per referral: €7.50
├─ Total payment: 100 × €7.50 = €750/month
└─ Annual: 100 referrals/month × 12 × €7.50 = €9,000/year
```

### 2.2 Financial Projections

**Conservative Scenario:**

```
Metric                          Q1      Q2      Q3      Q4      Annual
─────────────────────────────────────────────────────────────────────────
EUTB referrals sent            300     400     500     600     1,800
Referral conversion rate        15%     18%     20%     22%     18%
Converted users                 45      72      100     132     324
Commission per referral (€)     7       7.50    7.50    8       7.63
Quarterly commission            €315    €540    €750    €1,056  €2,661
─────────────────────────────────────────────────────────────────────────
Annual commission (Year 1):     €2,661 (conservative, ramp)
```

**Optimistic Scenario:**

```
Metric                          Q1      Q2      Q3      Q4      Annual
─────────────────────────────────────────────────────────────────────────
EUTB referrals sent            800     1,200   1,500   2,000   5,500
Referral conversion rate        25%     30%     35%     40%     32%
Converted users                 200     360     525     800     1,758
Commission per referral (€)     8       8       9       10      8.75
Quarterly commission            €1,600  €2,880  €4,725  €8,000  €17,205
─────────────────────────────────────────────────────────────────────────
Annual commission (Year 1):     €17,205 (optimistic)
```

**Most Likely Scenario (Year 1):** €7K-12K annual revenue

---

## 3. Product Integration: EUTB Referral Flow

### 3.1 Referral Tracking Implementation

**Technical Requirements:**

```
REFERRAL CODE SYSTEM:

Format: EUTB_[CityCode]_[CenterNumber]_[Timestamp]
Example: EUTB_Berlin_12_20250115

Components:
├─ EUTB: Constant prefix (identifies EUTB network)
├─ CityCode: 2-3 letter city abbreviation (BER=Berlin, MUC=Munich)
├─ CenterNumber: Unique center ID (1-10 per city typically)
└─ Timestamp: Date code (YYYYMMDD format)

QR CODE:
├─ URL: https://d-tech.de/join?ref=EUTB_Berlin_12_20250115
├─ Printed on: Business cards (100 per EUTB center × 200 centers = 20K cards)
└─ Design: D-tech + EUTB co-branded (builds partnership credibility)

USER SIGN-UP FLOW:
1. User scans QR → Redirected to d-tech with referral code
2. System logs: Referral source = "EUTB_Berlin_12"
3. User creates account (optional for free tier)
4. System attributes: This user = EUTB referral
5. Database record: { user_id, referral_code, conversion_date, converted }

MONTHLY REPORTING:
├─ Query database: Referrals from each EUTB center by month
├─ Count conversions: Which referrals converted to active users
├─ Calculate commission: (Conversions × €7-10) per center
├─ Generate invoice: "EUTB_Berlin_12: 25 conversions × €8 = €200"
└─ Pay: Wire transfer to EUTB-Verbund coordination center
```

---

## 4. Launch Strategy: 200 Centers Nationwide

### 4.1 Rollout Phases

**Phase 1: Pilot (Month 1-2)**
```
├─ Select 10 EUTB centers (1-2 per region)
├─ Distribute: QR code cards + marketing materials
├─ Success target: 50+ referrals per center in 6 weeks
├─ Conversion tracking: Real-time dashboard showing results
└─ Feedback: Gather counselor feedback; iterate design
```

**Phase 2: Regional Expansion (Month 3)**
```
├─ Expand to 50 EUTB centers (all major cities)
├─ Marketing: Co-branded posters + brochures in centers
├─ Training: 30-minute webinar for counselors ("How to recommend d-tech")
├─ Success target: 100+ referrals/week across 50 centers
└─ Timeline: 1 month
```

**Phase 3: National Rollout (Month 4+)**
```
├─ All 200 EUTB centers receive materials
├─ Annual event: EUTB-Verbund conference (promote partnership)
├─ Incentive: "Top 10 referring centers" get recognition + bonus commission
├─ Success target: 300+ referrals/week from nationwide network
└─ Timeline: Ongoing
```

---

## 5. Marketing & Communication Strategy

### 5.1 EUTB Counselor Materials

**What We Provide:**

```
1. BUSINESS CARDS (1,000 cards per center × 200 centers):
   Front side:
   ┌────────────────────────────────────┐
   │  d-tech  │  Deine Personales Budget│
   │           │  Deine Möglichkeiten   │
   │           │                        │
   │ www.d-tech.de                      │
   │ Referral Code: EUTB_Berlin_12      │
   │                                    │
   │ Scan QR Code → Start Now           │
   │ [QR CODE]                          │
   └────────────────────────────────────┘
   
   Back side (German):
   "Fragen Sie Ihren EUTB Berater nach Budgetberechnung!
    d-tech hilft Ihnen bei:
    • Persönliches Budget-Kalkulation
    • Assistive Tech Empfehlungen
    • Job-Carving für Arbeitgeber
    • Rechtliche Beratung & Einsprüche"

2. POSTERS (2 per center):
   A2 size; full-color; "Explore Your Personal Budget with d-tech"
   Shows: Diverse disabled individuals; icons for 5 modules

3. BROCHURES (100 per center):
   Tri-fold; German + illustrated; "d-tech: Your Disability Employment Guide"
   Features: Screenshot of calculator; success stories; QR code

4. COUNSELOR GUIDE (1 PDF; displayed at reception):
   "When to Recommend d-tech"
   ├─ User exploring personal budgets → d-tech calculator
   ├─ User job searching → Job Carving AI
   ├─ User appealing denial → AI Rights Consultant
   ├─ User needs assistant → Assistant Marketplace
   └─ User planning accommodation → Workplace Planner

5. CO-BRANDED WEB BADGE:
   "Supported by EUTB Network"
   Displayed on d-tech to show EUTB endorsement
```

### 5.2 Revenue Incentives for EUTB Participation

**Motivation Structure:**

```
HOW TO MAKE EUTB WANT TO PARTICIPATE:

1. DIRECT REVENUE:
   ├─ Per-referral commission: €5-10 each
   ├─ EUTB center receives: "You sent 25 referrals → €200 bonus"
   ├─ Motivation: Monthly revenue reward
   └─ Implementation: Pay bonus directly to EUTB-Verbund annually

2. PERFORMANCE RECOGNITION:
   ├─ Publish monthly: "Top 10 EUTB centers" (send referrals)
   ├─ Award: "d-tech Partner of the Month" recognition
   ├─ Motivation: Status + reputation
   └─ Venue: d-tech website + LinkedIn + EUTB newsletter

3. ENHANCED TOOLS:
   ├─ Provide EUTB with: Monthly dashboard showing referrals/conversions
   ├─ EUTB can track: "Our center sent 150 referrals; got 25 conversions"
   ├─ Motivation: Measure impact of counseling
   └─ Value: Proves counselors' effectiveness to funders

4. CO-MARKETING:
   ├─ Feature EUTB centers: "Find your local EUTB counselor"
   ├─ d-tech links to: EUTB-Verbund directory (200 centers)
   ├─ Motivation: EUTB gets visibility + users find support
   └─ Value: Mutual marketing (both platforms win)

5. TRAINING & SUPPORT:
   ├─ Provide: Free webinar training for EUTB counselors
   ├─ Topic: "How personal budgets work + when to refer to d-tech"
   ├─ Motivation: Counselors feel equipped; better referrals
   └─ Frequency: Quarterly updates as d-tech evolves
```

---

## 6. Product Integration: "Find Your Local EUTB"

### 6.1 EUTB Center Finder in d-tech

**How Users See EUTB Integration:**

```
AFTER COMPLETING PERSONAL BUDGET CALCULATOR:

d-tech shows:
┌─────────────────────────────────────────────┐
│ "Congratulations! Your budget is €2,700"    │
│                                              │
│ NEXT STEPS:                                  │
│ ✓ Budget calculated                         │
│ → Apply for official approval                │
│ → Find personal assistant                    │
│ → Plan workplace accommodation              │
│                                              │
│ WANT EXPERT GUIDANCE?                       │
│ ┌──────────────────────────────────────────┐│
│ │ Talk to your local EUTB counselor        ││
│ │ Free + independent disability support    ││
│ │                                           ││
│ │ 📍 EUTB centers near you:                 ││
│ │                                           ││
│ │ EUTB Berlin-Mitte                        ││
│ │ Invalidenstr. 115 | +49-30-123-4567      ││
│ │ Open: Mon-Fri 9am-5pm                    ││
│ │ [Get Directions] [Call] [Website]        ││
│ │                                           ││
│ │ EUTB Berlin-Spandau                      ││
│ │ Brunsbütteler Str. 123 | +49-30-234-5678││
│ │ Open: Tue-Thu 10am-4pm                   ││
│ │ [Get Directions] [Call] [Website]        ││
│ │                                           ││
│ │ EUTB Berlin-Wedding                      ││
│ │ Seestr. 45 | +49-30-345-6789             ││
│ │ Open: Mon-Fri 1pm-6pm                    ││
│ │ [Get Directions] [Call] [Website]        ││
│ │                                           ││
│ └──────────────────────────────────────────┘│
│                                              │
│ Attribution: "EUTB centers powered by       │
│ Ergänzende Unabhängige Teilhabeberatung"   │
└─────────────────────────────────────────────┘
```

**Technical Implementation:**
```
1. Import EUTB directory: 200 centers with addresses + phone + hours
2. Geo-locate user: Use postal code to find nearest EUTB centers (3 closest shown)
3. Display: Address, phone, hours, website link
4. Attribution: Always credit "Powered by EUTB-Verbund"
5. No tracking: Don't share user data with EUTB (privacy compliance)
```

---

## 7. Risk Assessment & Mitigation

| Risk | Probability | Severity | Mitigation |
|------|-------------|----------|-----------|
| Low referral conversion | Medium (35%) | Low | Optimize landing page; track why users don't convert; iterate |
| EUTB counselor resistance | Low (15%) | Medium | Train counselors; show ROI to their organization |
| Referral tracking errors | Low (10%) | Low | Weekly audit of QR codes; fix broken codes quickly |
| Commission payment delays | Low (10%) | Low | Automate monthly reporting; pay on fixed schedule |
| Lack of EUTB buy-in | Medium (25%) | Medium | Start with pilot centers; show success; expand slowly |

---

## 8. Financial Summary

**Investment Required:**
- Marketing materials (cards, posters, brochures): €3K-5K
- Training webinars: €1K (freelance trainer)
- Dashboard/tracking platform: €2K
- Total Year 1: €6K-8K

**Expected Revenue (Year 1):** €7K-12K
**Expected Revenue (Year 2):** €25K-50K (as network matures + more referrals)

**ROI Year 1:** Break-even to +€2K profit
**ROI Year 2+:** 3:1 (every €1 invested = €3-5 revenue)

**Strategic Value:** Beyond revenue:
- Trust amplification (government counselors recommend d-tech)
- User acquisition (50K+ EUTB users annually could flow to platform)
- Market validation (partnership with official disability service)
- Brand building (positioned as trusted disability employment solution)

**Recommendation:** **PROCEED**
- Low risk, modest revenue
- High strategic value (government endorsement)
- Simple implementation (referral tracking only)
- Aligns with BMAS mission (improving disability employment)

**Timeline:** Contact EUTB-Verbund within 30 days; signed partnership by end of Q1 2025
**Expected Result:** Referral network bringing 500+ users/month by Q4 2025
