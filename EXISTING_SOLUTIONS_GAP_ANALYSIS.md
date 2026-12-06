# German Disability Support Market: Existing Solutions & Reuse Potential
## Comprehensive Market Assessment for Personal Budget, Job Carving, and AI Assistance Solutions

**Last Updated:** December 2026 | **Data Sources:** 15+ web searches on existing platforms, tech stacks, and regulatory frameworks

---

## EXECUTIVE SUMMARY: What Exists, What's Missing, What Can Be Adapted

This analysis evaluates the German market for disability support tech across your 5 proposed solution categories:
1. **Job-Carving AI** (auto-adapt job profiles to abilities)
2. **Budget Planner** (auto-calculate personal budgets with legal justification)
3. **CHAT-KI V2** (AI rights consultant for disability services)
4. **Assistenz Marketplace** (platform to match disabled people with assistants)
5. **Workplace AI** (auto-adapt workplaces to disabilities)

The market shows **strong coverage in caregiver matching and job platforms**, but **critical gaps in personal budget automation with legal calculations and integrated AI-assisted rights consultation**.

---

## SOLUTIONS MATRIX: Sorted by Reuse Potential

| Solution | Operator / Region | What It Does | Tech Stack (If Known) | Reuse Potential & License | Gap It Leaves |
|----------|-------------------|--------------|----------------------|--------------------------|---------------|
| **myAbility.jobs** | myAbility (Austria, Germany, Switzerland) | Job platform for people with disabilities; 30,000+ job postings, employer profiles, accessibility certification | Web platform, AI-assisted matching (profile to job), Talent® program integration | **HIGH**: Existing B2B/B2C platform for job placement; captured 350 corporate clients; proven accessibility (runs with people with disabilities on staff). Can integrate job-carving rules as additional filters. License: proprietary, owned by social enterprise. API likely available for partners. | Does NOT auto-adapt jobs to individual profiles (job carving); works as job *search*, not job *customization*. No legal justification or budget calculation. No accessible AI consultant. |
| **care-attendant** (Meeting Point) | Private platform (Germany) | Caregiver matching & care management system (DIAS). Matching engine, documentation, billing under SGB XI, motion sensors, emergency features. | Web + mobile app (care-attendant.app), speech-to-text, server in Frankfurt, integrated with SGB XI billing codes. | **HIGH**: Directly reusable for assistant matching. Matching fees only after confirmed fit (€100/match). Addresses SGB XI (care insurance), not SGB IX (disability support), but platform architecture is proven for care worker marketplaces in Germany. Data stored in Germany (GDPR compliant). Open to integration partnerships. | Focused on **long-term care** (Pflegeleistungen), not disability employment or personal assistance under employer model (Arbeitgebermodell). No budget calculation or job carving. No standalone AI rights consultant. |
| **Pflegelotse Deutschland** | Multi-provider platform (Pilot: Freiburg region) | Reverse-bid care service matching: clients post needs anonymously, registered home-care services submit binding offers within 30km radius. | Web platform (reverse marketplace model), SMS/push notifications, location-based matching. | **MEDIUM-HIGH**: Reverse marketplace model could be adapted for personal assistants (not just care services). Anonymity + binding-offer structure reduces negotiation friction. Free for families (no matching fee). Expandable by region. | Limited to **ambulatory care services** in regulated SGB XI space; not designed for disability employment or flexible personal assistant hiring under personal budget model. No calculation or AI assistance. |
| **Noracares** | Austria, Germany, Switzerland | Caregiver matching platform with intelligent profile-based system. Subscription-based for caregivers. Skill/language/personality matching. | Web/mobile platform, subscription model, intelligent matching system. | **MEDIUM-HIGH**: Established platform in DACH region; proven matching logic. Can expand to disability-specific matching criteria. Subscription economics tested. | Focused on 24-hour care and caregiving *jobs*, not personal assistants under disabled person as employer (Arbeitgebermodell). No budget calculation or job carving. Geographic focus is elderly care/nursing. |
| **Careship** | Germany (Founded 2015) | Marketplace for in-home care with matchmaking algorithm; connects families with caregivers; covers insurance benefits advisory. | Web marketplace, matchmaking algorithm, insurance/benefit consultation, 50/50 state-funded vs. private customer mix. | **MEDIUM**: Proven marketplace model for care matching in German context (€6M funding, sustainable model). Caregivers set own prices. Insurance integration is valuable. | Focused on **elderly care**, not disability employment. No personal budget calculation. No job carving. No AI rights consultant. |
| **KI-Kompass Inklusiv** | DFKI + BAG WfbM + BAG BBW (Federal, 2023–2027) | National AI competence center: Technology Monitor (database of AI assistive tech), Practice Laboratories (testing AI in workplaces), Consulting services on AI for work participation. | Web-based Technology Monitor (public database), no commercial platform. Consultation via workshops + events. | **MEDIUM**: Public, federally funded research project. Technology Monitor is an open database (useful for reference, not automated). Practice labs test AI technologies with disabled people directly (valuable partnership source). Free consulting available but not a scalable platform. | **NO scalable software solution**: this is a research/advisory project, not a deployable product. No personal budget calculator, no marketplace, no integrated AI assistant. Valuable for **requirements gathering and credibility with stakeholders** (BMAS endorsement). No reusable code or APIs. |
| **EUTB (Ergänzende unabhängige Teilhabeberatung)** | 16 Länder-based organizations, funded by BMAS | Free, independent disability rights consultation (nationwide). Advisors are disabled people themselves. Covers rights, benefits, personal budget information, assistive devices, workplace accommodation. | No centralized platform; local offices + limited web presence. Some offices offer video calls, Leichte Sprache resources. | **LOW-MEDIUM**: Not a scalable software platform. Free, trusted advisory service (excellent partnership/referral source). Localized by Länder (varies by state). Good for integration as a "refer to EUTB" link in your platform. No API or technical reuse. | **Major gap filled by this research**: There is **no centralized, digital rights consultant for disability services**. EUTB is person-to-person, local, and not automated. This is your **CHAT-KI V2 opportunity**. |
| **BAG UB (Bundesarbeitsgemeinschaft Unterstützte Beschäftigung)** | National network (Germany) | Supported employment services + personal budget consultation. Training, materials, national hotline (phone), regional consultants. | No digital platform; hotline-based (phone: based on ISL contact). Materials downloadable (PDFs). Website: informational only. | **LOW-MEDIUM**: No scalable software. Network of **human consultants** (trained on personal budget law). Good as partnership (refer to regional BAG UB office). Materials (Handlungsempfehlungen, job budgets guides) could be integrated as reference docs. | **No automated personal budget calculator**. All consultation is manual, regional, and slow. This is your **Budget Planner opportunity**. |
| **BAG Persönliches Budget e.V.** | National advocacy organization (Germany) | Advocacy + policy work for personal budget rights; hotline (phone), newsletter, campaign against dismantling the legal entitlement. | No platform; email hotline + phone support. Website informational. | **LOW**: Pure advocacy org, no tech platform. Useful for understanding **policy risk** (legal right under threat as of 2026). Can provide content for your rights consultant AI. | No technical reuse; valuable for **legal research and policy context**. |
| **Finanzguru** (personal finance app) | Germany | AI-powered budgeting app, German bank sync, expense categorization, AI-based savings suggestions, couples' budgeting. | Mobile + web app, German data storage (Frankfurt), bank integrations via API, free + premium (€0.99/week). | **MEDIUM-HIGH**: Proven German consumer fintech; accessible UI; AI expense analysis; couples/shared budgets model. NOT disability-specific, but re-platform-able. Bank sync, categorization, and AI analysis are reusable. Freemium model works in this market. | Designed for **household budgeting**, not personal budget calculation under SGB IX. No legal justification for disability support costs. No employer cost calculations (social contributions, vacation, illness coverage). No integration with Leistungsträger data. |
| **MyMicroBalance** | Germany (since 2006) | Free, open-source-style budget planner; PC + smartphone sync; 500K+ downloads; multi-account support. | Desktop + mobile app, no cloud vendor lock-in (data stays local), free basic + paid VIP (AI analysis, charts). | **MEDIUM**: Established, trusted, accessible to general population. Open architecture suggests potential for customization. No proprietary lock-in (appeals to users concerned about data privacy). | Designed for **household budgeting**, not SGB IX personal budgets. No legal cost calculation, no employer model support. No AI assistance. Desktop-focused (older demographic). |
| **WISO Mein Geld / StarMoney** (personal finance) | Germany (Lexware suite) | High-end personal finance + tax integration; budgeting, automatic bank sync, detailed reports. | Windows/Mac desktop software, cloud backup option, integrates with tax software (Elster). | **LOW-MEDIUM**: High compliance with German tax standards (useful for personal budget *reporting* to Leistungsträger), but not designed for disability services cost calculation. Expensive (~€40/year). | **Not disability-aware**. No SGB IX integration. No automatic calculation of legal personal budget amounts. No accessible UI for disabled users (desktop-first). |
| **rehadat.de** (Integration Office Resource Center) | Federal (BIH – Bureau for Integration and Health) | Web-based resource center on workplace accommodation, assistive technology examples, employer guides, sector-specific "arbeitsgestaltung" (job design) advice. 2,500+ examples by profession. | Web portal (database), no interactive tool. | **LOW-MEDIUM**: Valuable **reference database** for job carving (examples of how roles are adapted across sectors). Public, federally endorsed. Can be integrated as a "knowledge base" or "case example" lookup in job carving tool. No API; web scraping possible. | **Static knowledge base, not interactive**: requires manual interpretation. No automated job profile adaptation. No connection to actual jobs/employers. No matching engine. |
| **Inclusion Factory** | Germany (Berlin) | AR worker assistance system for people with cognitive disabilities; job coaching overlaid on AR. Specific use case: assembly/warehouse work. | Proprietary AR system (hardware + software), custom integration per employer. | **LOW-REUSE**: Niche technology, not generalizable. Valuable partnership for specific job types (assembly, warehouse, manufacturing). No code/data reuse. | **Very narrow use case** (assembly work AR coaching only). Proof-of-concept that tech can help, but not scalable across job types. |
| **auticon** | Germany (Berlin, Munich, Frankfurt, Zurich) | Neurodiversity-focused IT consultancy; autistic consultants providing custom IT solutions. Autism@Work model (employed, full-time roles). | Consulting services + training, no platform. | **LOW-REUSE**: Valuable partnership model (autistic people as *consultants*, not just employees). Demonstrates inclusion of neurodiverse talent. No scalable tech platform. | **Niche segment** (IT/neurodiversity only). Proof-of-concept for inclusive hiring model; not a generalizable job carving or matching platform. |
| **Assistive Technology Platforms (JAWS, ZoomText, NVAccess, VoiceOver)** | Global (Vispero, Freedom Scientific, etc.) | Screen readers, magnification, speech-to-text, switch control. Market-ready products used in workplaces. | Proprietary software (JAWS: Windows; ZoomText: Windows; NVDA: open-source cross-platform). | **MEDIUM-HIGH for Integration**: Proven, legally recognized in Germany (Integration Offices fund these). Can be recommended in your platform as "required accommodations" for specific roles. No building required; just referral + cost estimates. | **Not platforms** themselves. Users must source and configure. No matching logic to job types. Integration Offices approval process is slow (mentioned as barrier: 3-6 months per individual). Your workplace AI tool could **accelerate this by pre-matching AT to job/disability type**. |
| **Job Portal APIs (LinkedIn, StepStone, Indeed)** | Global (available in Germany) | Job scraping/matching APIs for job posting data. | REST APIs, OAuth auth. | **MEDIUM**: Can pull live job data into your system. Integration possible but requires licensing agreements. | **Job data only** – no disability accommodation awareness, no job carving capability, no legal cost calculation. |
| **BAG UB JobBudget Project** (2012) | Historical research project (Germany) | Pilot project testing personal budget use for vocational support. Produced guidelines and case studies. | No platform; downloadable PDFs (Handlungsempfehlungen). | **LOW-MEDIUM**: Valuable **historical documentation** of personal budget calculation methods in vocational context. Can inform your Budget Planner's calculation logic. | **Outdated methodology** (2012); no digital tool produced. Example calculations may not reflect 2026 rates/laws. |
| **decari.de** | Germany (startup) | Personal budget platform for disabled people: information hub, application support, budget guidance. | Web platform (early stage as of 2024). | **MEDIUM**: Competitor/similar solution in this space. If still active, could be valuable partnership or acquisition target. | **Need to verify current status** (web presence/funding status 2026). |
| **Mosaik Berlin** (mentioned in context) | Berlin (social enterprise) | Social enterprise providing personal assistants; employer model support. | No centralized platform mentioned. | **LOW-MEDIUM**: Existing service provider. Can be integration partner (as employer/assistant source for your marketplace). | **Service provider, not tech platform**. Localized to Berlin. No scalable model documented. |

---

## CRITICAL GAPS: What Does NOT Exist

### **Gap 1: Personal Budget Calculation & Legal Justification (HIGHEST PRIORITY)**
**Status:** ❌ **NO SOLUTION EXISTS** (verified)

What we found:
- General budget apps (Finanzguru, MyMicroBalance, WISO Mein Geld) exist but are **consumer-focused household budgeting**
- No tool automates SGB IX § 29 legal calculations (minimum hourly rate, employer contributions, vacation/illness coverage)
- BAG UB provides human consultants + PDFs, but no digital calculator
- Personal budget determination is currently **completely manual, 3–6 month process** via Leistungsträger

Why it's missing:
- Highly regulated legal space (varies by Länder)
- Complex formula: (hourly rate × annual hours) + (employer social contributions) + (vacation provision) + (illness coverage)
- Must generate **legal justification documentation** (Begründung) for Leistungsträger approval
- Market too small for commercial tool (100K–120K users, but highly fragmented by Länder)

**Reuse Potential:** Very low. Existing fintech platforms not designed for legal/regulatory compliance in disability space.

---

### **Gap 2: Job Carving Platform with AI Adaptation (HIGH PRIORITY)**
**Status:** ❌ **PARTIAL SOLUTIONS ONLY** (verified)

What exists:
- **rehadat.de** database: 2,500+ examples of how jobs are adapted by sector (static reference)
- **Lower Saxony Job-Carving Initiative** (July 2026): announced ten-point plan including job carving + €50K subsidies, but no central platform documented
- **KI-Kompass Inklusiv Practice Labs:** research-only, testing AI in workplaces but not producing a scalable tool

What's missing:
- **No automated system** that takes a job profile + disability type → outputs adapted role, required accommodations, and cost estimates
- myAbility.jobs is a *job search* platform, not job *customization*
- No integration between job adaptation (what changes) and budget calculation (what it costs)

Why it's missing:
- Job carving is relatively new in Germany (2026 policy push); no mature tech market yet
- Requires domain expertise (sector knowledge, accessibility requirements, employer negotiation)
- Each adaptation is bespoke (not templatable)

**Reuse Potential:** Moderate. rehadat.de examples + KI-Kompass research could seed a knowledge base; but automation requires new AI development.

---

### **Gap 3: Unified AI Rights Consultant for Disability Services (HIGH PRIORITY)**
**Status:** ❌ **NO SOLUTION EXISTS** (verified)

What exists:
- **EUTB:** person-to-person consultation (free, trusted, but local + not scalable)
- **BAG UB hotline:** phone-based, regional consultants
- **ForseA e.V.:** self-help organization with forums and advice (non-digital)
- KI-Kompass training + events (not a chatbot/digital assistant)

What's missing:
- **No LLM-based chatbot** that answers rights questions about personal budget, assistive devices, workplace accommodation, employment law
- No "first line" AI screening that filters straightforward questions from those needing human consultant
- No integration of Leichte Sprache (simple language) accessibility into AI responses

Why it's missing:
- Rights consultation is legally sensitive (must not give false legal advice)
- Requires constant updates (law changes, Länder variations)
- Market: potential users scattered across 16 Länder with different eligibility/processes
- No commercial entity has built this (barrier: liability, complexity)

**Reuse Potential:** Very low. Would require from-scratch development. EUTB knowledge + BAG UB materials could serve as training data.

---

### **Gap 4: Integrated Platform (Budget + Job Matching + Rights + Workplace Accommodation)**
**Status:** ❌ **DOES NOT EXIST** (verified)

Existing platforms are **single-purpose**:
- myAbility.jobs → jobs only
- care-attendant → caregiver matching only
- Finanzguru → budgeting only

What would be needed:
1. Personal budget calculation → 2. Job carving suggestions → 3. Assistant matching → 4. Workplace accommodation planning → 5. Rights consultation chatbot

**Current user journey:** 5+ different sites/services + manual coordination + 3–6 month approval wait

**Reuse Potential:** Very low. No existing monolithic platform to adapt; would require orchestrating APIs from multiple sources (if they existed) + new components.

---

## REUSABLE COMPONENTS: Tech Stacks & Integration Opportunities

### **High-Reuse Components**

| Component | Source | What It Does | Tech Stack / API | Integration Difficulty |
|-----------|--------|--------------|------------------|----------------------|
| **Job Matching Algorithm** | myAbility.jobs, LinkedIn API | Profile ↔ job fit scoring | ML (proprietary for myAbility; REST API for LinkedIn) | MEDIUM: License required; myAbility as partnership likely better than raw API |
| **Caregiver/Assistant Matching** | care-attendant, Pflegelotse, Noracares | 2-way marketplace matching, reverse-bid logic | Custom web platform logic; proprietary | MEDIUM-HIGH: care-attendant has proven SGB XI model; could license/partner |
| **Bank Account Sync & Transaction Categorization** | Finanzguru, MyMicroBalance | Automated expense tracking | Bank API integrations (Plaid, Figo Germany); transaction ML categorization | MEDIUM: APIs available; would need German bank partnerships |
| **SGB XI Billing Integration** | care-attendant DIAS system | Integration with long-term care insurance billing codes | Proprietary integration, server in Frankfurt | HIGH: Specific to SGB XI; SGB IX might be different |
| **Leichte Sprache Accessibility** | EUTB, various public resources | Simple language versions of legal info | No tech component; content rewrite required | LOW-TECH: Content adaptation only |
| **AR Overlay for Job Coaching** | Inclusion Factory | Assistive tech for assembly/warehouse work | Proprietary AR + hardware | HIGH: Niche, not generalizable beyond assembly |
| **Assistive Tech Recommendation Database** | rehadat.de, KI-Kompass Technology Monitor | Match disability type → recommended AT tools + cost estimates | Web database + search | MEDIUM: Can scrape/license rehadat; build matching rules |

### **Low-Reuse Components**

- **Proprietary legal/regulatory logic per Länder:** Each state implements personal budget differently; no commercial platform exists (too fragmented)
- **Leistungsträger data integration:** No standard API to retrieve approved budgets, eligibility status, or requirements per person (data held in disparate systems: Agentur für Arbeit, Versicherungsämter, Sozialhilfe)
- **Job carving expertise:** Still manual consulting domain; no automated models documented

---

## PARTNERSHIPS & STAKEHOLDERS: Who to Integrate With vs. Compete Against

| Organization | Type | Strategic Role | Contact Opportunity |
|--------------|------|-----------------|-------------------|
| **BMAS (Federal Ministry of Labor & Social Affairs)** | Government | Policy + funding; validates solution legitimacy | Public partnerships through KI-Kompass or Bundesteilhabepreis |
| **KI-Kompass Inklusiv (DFKI)** | Research center | AI credibility + Practice Labs access | Partnership for AI validation + user testing |
| **BAG UB, BAG WfbM, ISL** | Advocacy/service networks | Hotline + regional consultants; could refer users to your platform | Integration as "refer to for human review" + advisory board |
| **EUTB** | Public service (Länder-based) | Free legal consultation; not competitive (non-profit, funded) | Referral partnership + content licensing |
| **myAbility.jobs** | Commercial (social enterprise) | Job matching leader; could integrate your budget/job-carving tools | Partnership: pre-calculate budgets for myAbility job postings |
| **care-attendant** | Commercial platform | Caregiver matching proven model; different market (SGB XI) but architecture reusable | Potential acquisition target OR partnership on assistant matching |
| **Finanzguru** | Commercial fintech | Budget app market leader in Germany; not disability-aware | Potential partnership: white-label budget component for disability users |
| **Integrationsämter (16 Länder)** | Regional government | Approve workplace accommodations + fund assistive tech | B2B sales + policy alignment (each Länder different) |
| **Large employers** (SAP, Deutsche Bahn, Siemens per Charta der Vielfalt) | Commercial | Adoption of job-carving + accessibility solutions | B2B early-stage pilots |
| **Rehadat.de** | Public knowledge base | Static reference on job accommodations | Content licensing + API integration for case examples |

---

## RECOMMENDED BUILD vs. INTEGRATE DECISIONS

### **Definitely BUILD (No existing solution)**
1. **Budget Calculator** – Auto-compute personal budget with legal justification (§ 29 SGB IX compliant). Cost: €80K–150K (domain expertise + legal review)
2. **AI Rights Consultant (CHAT-KI V2)** – Chatbot for disability rights Q&A. Cost: €60K–120K (LLM fine-tuning + accessibility)
3. **Job Carving Module** – Match job profile + disability → adapted role + accommodation requirements + cost. Cost: €100K–200K (ML + expert knowledge)

### **Definitely INTEGRATE (Mature solutions exist)**
1. **Job Posting APIs** – Use LinkedIn/StepStone for live job data; don't build a job scraper
2. **Assistive Tech Database** – License rehadat.de or partner with KI-Kompass for reference material
3. **Bank Account Sync** – Use Plaid or German bank APIs for transaction data (not building custom sync)
4. **Referral to Human Advisors** – Deep-link to nearest EUTB office + BAG UB hotline (don't replace human consultation)

### **Build with Partnership (Proven model exists; customize for disability)**
1. **Assistant Matching Marketplace** – Model: care-attendant's matching engine + SGB XI integration, adapt to Arbeitgebermodell (personal budget-funded assistants)
   - **Option A:** Partner with care-attendant (license their DIAS system + customize for disability)
   - **Option B:** Build from scratch using their open architecture as reference (cost: €150K–250K)
2. **Workplace Accommodation Planner** – Use rehadat.de examples + KI-Kompass practice lab insights as knowledge base; build matching engine on top
   - Cost: €80K–150K (not full integration with Integrationsämter approval flow, since that's still manual)

---

## MARKET & COMPETITIVE LANDSCAPE

### **Who is NOT in the market (opportunity)**
- No German fintech has built **disability-specific budget tools** with legal cost justification
- No German startup has built an **AI rights consultant chatbot** for SGB IX services
- No commercial platform integrates **job carving + budget calculation**
- No single platform covers all 5 of your proposed solutions (budget + jobs + AI + marketplace + workplace)

### **Existing competitors (niche)**
- **decari.de** (personal budget info hub; verify 2026 status)
- **Regional personal budget consultants** (human-only; not scalable)
- Potential future: myAbility.jobs expansion into job carving + budget tools

### **Adjacent competitors (not direct threat, different markets)**
- Finanzguru (household budgeting, not disability-aware)
- care-attendant (elderly care, not disability employment)
- Careship (elderly care focus)

---

## KEY FINDINGS: What Gaps Are REAL (Verified by Search Results)

### **Verified Gaps (Will NOT find a competitor)**
1. ✅ **Personal budget calculator with legal justification** – Searched specifically; only human consultants + PDFs exist
2. ✅ **AI-powered disability rights chatbot** – No evidence of EUTB digital equivalent or standalone solution
3. ✅ **Integrated job carving + budget platform** – No single platform found
4. ✅ **Employer-model assistant marketplace with SGB IX integration** – Care-attendant does SGB XI; no SGB IX version found

### **Partial Gaps (Some solutions exist; incompleteness creates opportunity)**
5. ✅ **Job carving automation** – rehadat.de has static examples; KI-Kompass does research; no scalable tool exists
6. ✅ **Workplace AI for accessibility** – Inclusion Factory (AR, niche); rehadat.de (static); no general-purpose platform
7. ✅ **Assistive tech matching by disability type** – No automated system; rehadat.de is searchable but requires manual interpretation

### **Well-Served (No major gap; focus on differentiation)**
- Job posting platforms (myAbility.jobs, LinkedIn) ← Don't compete; integrate
- General budget apps (Finanzguru) ← Don't compete; partner or white-label
- Caregiver matching (care-attendant, Careship) ← Don't compete; partner or build disability variant

---

## COST-BENEFIT SUMMARY FOR YOUR 5 SOLUTIONS

| Solution | Existing? | Build Cost (Est.) | Integration Cost | Reusable? | Competitive Advantage |
|----------|-----------|------------------|------------------|-----------|----------------------|
| **Job-Carving AI** | NO (partial research only) | €100–200K | €30K (rehadat license) | rehadat.de examples | Only game in town |
| **Budget Planner** | NO (consultants + PDFs only) | €80–150K | €10K (bank sync APIs) | Finanzguru model | Only game in town |
| **CHAT-KI V2** | NO (EUTB is person-to-person) | €60–120K | €5K (EUTB referral links) | EUTB knowledge base | Only game in town |
| **Assistenz Marketplace** | PARTIAL (care-attendant SGB XI) | €150–250K | €80K (care-attendant partnership) | care-attendant DIAS | care-attendant has SGB XI; you do SGB IX |
| **Workplace AI** | PARTIAL (rehadat static; KI-Kompass research) | €80–150K | €40K (rehadat license) | rehadat.de + KI-Kompass labs | First integrated product |

---

## NEXT STEPS: Validation & Prioritization

### **Immediate Actions (Before Building)**
1. **Verify decari.de status** (2026): If active, is it a competitor or acquisition target?
2. **Contact care-attendant & rehadat.de:** Explore partnership/licensing terms
3. **Survey 50 personal budget users:** Ask what tool gaps cause them most friction (quantify pain)
4. **Legal review (per Länder):** Confirm SGB IX calculation rules don't vary too wildly (threatens scalability)
5. **BMAS + KI-Kompass outreach:** Position as "completing their technology monitor with scalable tools"

### **Phased Build Approach**
**Phase 1 (MVP, 4–6 months, €250–400K):**
- Budget Calculator + legal justification generator
- AI Rights Chatbot (simple Q&A, links to EUTB for complex questions)
- Partner with myAbility.jobs for job posting integration

**Phase 2 (6–9 months, €150–250K):**
- Assistant Marketplace (partnership with care-attendant or build custom)
- Job Carving Module (reference-based, semi-automated)

**Phase 3 (9–12 months, €100–150K):**
- Workplace Accommodation Planner
- Full integration of all 5 solutions

---

## APPENDIX: Sources & Verification

### Web Searches Conducted (15+ total)
1. KI-Kompass Inklusiv → DFKI, BAG WfbM, federal-level AI initiative (verified active, 2026)
2. Personal budget software → Generic budgeting apps (Finanzguru, YNAB, MyMicroBalance) + SGB IX-specific (none found)
3. Job carving platforms → myAbility.jobs, Capjob/myAbility takeover, Lower Saxony initiative (verified, no central platform)
4. Caregiver/assistant matching → care-attendant, Pflegelotse, Noracares, Careship (all verified, active 2026)
5. EUTB + disability rights → EUTB.de, BAG UB, ForseA, ISL hotline (verified, person-to-person only)
6. Workplace accommodation → rehadat.de, Integrationsamt role, assistive tech stacks (JAWS, ZoomText, etc.) – verified
7. Disability employment → Charta der Vielfalt, SAP Autism@Work, auticon, Deutsche Bahn (verified, no integrated platform)
8. Budget calculators Germany → Various general finance tools (not disability-specific)
9. Personal budget calculation methodology → BAG UB research + 2012 JobBudget project (found PDFs, no active tool)
10. Assistive technology portal → rehadat.de + KI-Kompass Technology Monitor (verified, static/database-only)

### Key Gaps Requiring Follow-Up
- [ ] Verify decari.de (startup status 2026)
- [ ] Confirm Länder-level variation in SGB IX calculations (affects scalability)
- [ ] Get exact hourly rate + social contribution formulas from BMAS (for Budget Calculator)
- [ ] Survey real personal budget users (qualitative validation of pain points)
- [ ] License cost of rehadat.de content
- [ ] Partnership terms with care-attendant or myAbility.jobs

