# German Disability Support Tech Stack Guide (Deutscher Leitfaden)

**Comprehensive Market Analysis & Implementation Strategy for Personal Budget, Job Carving, and AI Assistant Solutions in Germany**

🇩🇪 **Vollständige Marktanalyse und Implementierungsstrategie für Persönliches Budget, Job Carving und KI-Assistenz-Lösungen in Deutschland**

---

## 📚 Содержание / Table of Contents

- [English Overview](#english-overview)
- [Deutsche Übersicht](#deutsche-übersicht)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [Key Findings](#key-findings)

---

## English Overview

This repository provides a **comprehensive technical and market analysis** for building AI-powered solutions to support people with disabilities in Germany, specifically focused on:

1. **Personal Budget Calculation** (Persönliches Budget nach § 29 SGB IX)
2. **Job Carving Automation** (Auto-adapt job profiles to individual abilities)
3. **AI Rights Consultant Chatbot** (CHAT-KI V2)
4. **Assistant Marketplace** (Match disabled people with personal assistants)
5. **Workplace Accommodation Planner** (Auto-generate accessibility solutions)

### Who This Is For

- **Tech Entrepreneurs**: Building fintech/social tech solutions in disability space
- **Policy Makers**: Understanding what tech solutions already exist vs. what's missing
- **Social Enterprises**: Planning integration with existing platforms
- **Disability Rights Organizations**: Understanding market landscape and opportunities
- **German Government (BMAS, Länder)**: Identifying gaps for funding/policy interventions
- **Investors**: Understanding market size, gaps, and go-to-market strategy

### Market Size & Opportunity

- **100,000–120,000 people** actively use personal budgets in Germany
- **€6 billion/year** spent through personal budgets
- **50–60% underutilization rate** (people get less than they're entitled to)
- **3–6 month approval process** (delays due to manual calculation and bureaucracy)
- **5% employment quota** for people with disabilities (not being met; compensation levies collected instead)

---

## Deutsche Übersicht

Dieses Repositorium bietet eine **umfassende technische und Marktanalyse** für den Aufbau von KI-gestützten Lösungen zur Unterstützung von Menschen mit Behinderungen in Deutschland, speziell konzentriert auf:

1. **Persönliche Budgetberechnung** (Persönliches Budget nach § 29 SGB IX)
2. **Job-Carving-Automatisierung** (Arbeitsplätze an individuelle Fähigkeiten anpassen)
3. **KI-Rechtsberater-Chatbot** (CHAT-KI V2)
4. **Assistenz-Marktplatz** (Menschen mit Behinderungen mit persönlichen Assistenten abgleichen)
5. **Planer für barrierefreie Arbeitsplätze** (Automatisch Barrierefreiheitslösungen generieren)

### Marktgröße und Chancen

- **100.000–120.000 Menschen** nutzen aktiv persönliche Budgets in Deutschland
- **€6 Milliarden/Jahr** werden über persönliche Budgets ausgegeben
- **50–60% Unternutzungsquote** (Menschen bekommen weniger als ihnen zusteht)
- **3–6 Monate Genehmigungsverfahren** (Verzögerungen durch manuelle Berechnung und Bürokratie)
- **5% Einstellungsquote** für Menschen mit Behinderungen (wird nicht erfüllt; Ausgleichsabgaben werden stattdessen eingezogen)

---

## Project Structure

```
german-disability-tech-guide/
│
├── README.md (this file)
├── LICENSE (MIT / CC0)
│
├── 📂 00-MARKET-ANALYSIS/
│   ├── 01-EXISTING-SOLUTIONS.md
│   ├── 02-MARKET-GAPS.md
│   ├── 03-COMPETITIVE-LANDSCAPE.md
│   ├── 04-MARKET-SIZE-FORECAST.md
│   └── 05-STAKEHOLDER-MAPPING.md
│
├── 📂 01-PERSONAL-BUDGET-CALCULATOR/
│   ├── 01-SPECIFICATION.md
│   ├── 02-TECHNICAL-ARCHITECTURE.md
│   ├── 03-IMPLEMENTATION-GUIDE.md
│   ├── 04-LEGAL-COMPLIANCE.md
│   ├── 05-CALCULATION-FORMULAS.md
│   ├── examples/
│   │   ├── blind-woman-example.json
│   │   ├── deaf-accountant-example.json
│   │   └── wheelchair-user-example.json
│   └── code/
│       ├── budget_calculator.py
│       └── sgb_ix_compliance.json
│
├── 📂 02-JOB-CARVING-AI/
│   ├── 01-SPECIFICATION.md
│   ├── 02-AI-ARCHITECTURE.md
│   ├── 03-IMPLEMENTATION-GUIDE.md
│   ├── 04-JOB-ADAPTATION-RULES.md
│   ├── examples/
│   │   ├── blind-accountant-adaptation.json
│   │   ├── adhd-manager-adaptation.json
│   │   └── wheelchair-user-jobs.json
│   └── code/
│       ├── job_carving_engine.py
│       └── adaptation_rules.yaml
│
├── 📂 03-AI-RIGHTS-CONSULTANT/
│   ├── 01-SPECIFICATION.md
│   ├── 02-LLM-STRATEGY.md
│   ├── 03-TRAINING-DATA.md
│   ├── 04-LEICHTE-SPRACHE.md
│   ├── 05-SAFETY-GUIDELINES.md
│   ├── training-data/
│   │   ├── sgb-ix-laws.md
│   │   ├── common-questions-answers.json
│   │   ├── leichte-sprache-examples.md
│   │   └── legal-cases.md
│   └── code/
│       ├── chatbot_config.yaml
│       └── safety_filters.py
│
├── 📂 04-ASSISTANT-MARKETPLACE/
│   ├── 01-SPECIFICATION.md
│   ├── 02-PLATFORM-ARCHITECTURE.md
│   ├── 03-MATCHING-ALGORITHM.md
│   ├── 04-LEGAL-FRAMEWORK.md
│   ├── 05-BUSINESS-MODEL.md
│   ├── examples/
│   │   ├── matching-scenarios.json
│   │   └── pricing-models.json
│   └── code/
│       ├── matching_engine.py
│       └── sgb-ix-integration.py
│
├── 📂 05-WORKPLACE-ACCOMMODATION-PLANNER/
│   ├── 01-SPECIFICATION.md
│   ├── 02-REHADAT-INTEGRATION.md
│   ├── 03-ACCOMMODATION-DATABASE.md
│   ├── 04-COST-ESTIMATION.md
│   └── code/
│       ├── accommodation_recommender.py
│       └── cost_calculator.py
│
├── 📂 06-INTEGRATION-STRATEGY/
│   ├── 01-myAbility-jobs-integration.md
│   ├── 02-care-attendant-partnership.md
│   ├── 03-rehadat-license.md
│   ├── 04-eutb-referral-system.md
│   ├── 05-bag-ub-network.md
│   └── 06-leistungstrager-api-spec.md
│
├── 📂 07-LEGAL-COMPLIANCE/
│   ├── 01-SGB-IX-OVERVIEW.md
│   ├── 02-DATA-PROTECTION-GDPR.md
│   ├── 03-ACCESSIBILITY-WCAG-BITV.md
│   ├── 04-LIABILITY-INSURANCE.md
│   ├── 05-LAENDER-VARIATIONS.md
│   └── 06-REGULATORY-FRAMEWORK.md
│
├── 📂 08-FINANCIAL-MODELS/
│   ├── 01-REVENUE-PROJECTIONS.md
│   ├── 02-BUILD-COSTS.md
│   ├── 03-OPERATING-EXPENSES.md
│   ├── 04-PRICING-STRATEGY.md
│   ├── 05-FUNDING-SOURCES.md
│   └── spreadsheets/
│       ├── 5-year-financial-model.xlsx
│       └── funding-scenarios.xlsx
│
├── 📂 09-GO-TO-MARKET/
│   ├── 01-LAUNCH-STRATEGY.md
│   ├── 02-EARLY-ADOPTER-ACQUISITION.md
│   ├── 03-PARTNERSHIP-STRATEGY.md
│   ├── 04-MARKETING-MESSAGING.md
│   ├── 05-REGULATORY-APPROVAL-PATH.md
│   └── templates/
│       ├── pitch-deck-outline.md
│       └── partnership-agreement-template.md
│
├── 📂 10-CASE-STUDIES/
│   ├── 01-KI-KOMPASS-INKLUSIV.md
│   ├── 02-myAbility-jobs.md
│   ├── 03-care-attendant.md
│   ├── 04-rehadat-de.md
│   └── 05-lower-saxony-job-carving.md
│
├── 📂 11-RESEARCH-DATA/
│   ├── disability-employment-stats.json
│   ├── personal-budget-usage-data.json
│   ├── assistive-tech-database.json
│   └── leistungstrager-contact-list.json
│
├── 📂 12-TOOLS-TEMPLATES/
│   ├── business-plan-template.md
│   ├── pitch-deck-template.pptx
│   ├── partnership-mou-template.docx
│   ├── lean-canvas-template.md
│   └── competitive-analysis-template.xlsx
│
└── 📂 13-RESOURCES/
    ├── GLOSSARY.md
    ├── QUICK-REFERENCE.md
    ├── RECOMMENDED-READING.md
    └── USEFUL-LINKS.md
```

---

## Quick Start

### For Project Managers / Product Managers:
1. Start with: **[00-MARKET-ANALYSIS/02-MARKET-GAPS.md](00-MARKET-ANALYSIS/02-MARKET-GAPS.md)**
2. Then read: **[01-PERSONAL-BUDGET-CALCULATOR/01-SPECIFICATION.md](01-PERSONAL-BUDGET-CALCULATOR/01-SPECIFICATION.md)**
3. Review: **[08-FINANCIAL-MODELS/01-REVENUE-PROJECTIONS.md](08-FINANCIAL-MODELS/01-REVENUE-PROJECTIONS.md)**

### For Developers:
1. Start with: **[01-PERSONAL-BUDGET-CALCULATOR/02-TECHNICAL-ARCHITECTURE.md](01-PERSONAL-BUDGET-CALCULATOR/02-TECHNICAL-ARCHITECTURE.md)**
2. Then read: **[01-PERSONAL-BUDGET-CALCULATOR/05-CALCULATION-FORMULAS.md](01-PERSONAL-BUDGET-CALCULATOR/05-CALCULATION-FORMULAS.md)**
3. Review code examples: **[01-PERSONAL-BUDGET-CALCULATOR/code/](01-PERSONAL-BUDGET-CALCULATOR/code/)**

### For Policy Makers:
1. Start with: **[00-MARKET-ANALYSIS/04-MARKET-SIZE-FORECAST.md](00-MARKET-ANALYSIS/04-MARKET-SIZE-FORECAST.md)**
2. Then read: **[07-LEGAL-COMPLIANCE/01-SGB-IX-OVERVIEW.md](07-LEGAL-COMPLIANCE/01-SGB-IX-OVERVIEW.md)**
3. Review: **[09-GO-TO-MARKET/05-REGULATORY-APPROVAL-PATH.md](09-GO-TO-MARKET/05-REGULATORY-APPROVAL-PATH.md)**

### For Investors:
1. Start with: **[08-FINANCIAL-MODELS/01-REVENUE-PROJECTIONS.md](08-FINANCIAL-MODELS/01-REVENUE-PROJECTIONS.md)**
2. Then read: **[00-MARKET-ANALYSIS/03-COMPETITIVE-LANDSCAPE.md](00-MARKET-ANALYSIS/03-COMPETITIVE-LANDSCAPE.md)**
3. Review: **[09-GO-TO-MARKET/01-LAUNCH-STRATEGY.md](09-GO-TO-MARKET/01-LAUNCH-STRATEGY.md)**

---

## Key Findings

### ✅ What EXISTS (and can be integrated):
1. **myAbility.jobs** – 30,000 job seekers, 350 employers, largest disability job platform in Germany
2. **care-attendant** – Proven matching algorithm for caregivers, €100 per match fee
3. **KI-Kompass Inklusiv** – Federal AI competence center with €5M+ funding (2023–2027)
4. **rehadat.de** – Database of 2,500+ workplace accommodation examples
5. **EUTB** – Free independent disability rights consultation (person-to-person, not digital)

### ❌ What DOES NOT EXIST (critical gaps):
1. **Personal Budget Calculator** – No automated tool calculates SGB IX budgets with legal justification
2. **AI Rights Consultant** – No chatbot for disability rights Q&A
3. **Job Carving Platform** – No automated system for adapting job profiles
4. **Integrated Platform** – No single platform combining budget + jobs + AI + marketplace

### 💰 Market Opportunity:
- **100,000–120,000 active users**
- **€6 billion/year** in personal budgets
- **€80–150K build cost** per module (Budget Calculator, AI Chatbot, Job Carving)
- **€30–50/month** potential subscription revenue
- **Government funding available** (BMAS, Länder grants €100K–2M)

### 🚀 Recommended Phased Approach:
**Phase 1 (Months 1–6, €250–400K):**
- Personal Budget Calculator
- AI Rights Consultant Chatbot
- myAbility.jobs integration

**Phase 2 (Months 6–9, €150–250K):**
- Assistant Marketplace
- Job Carving Module

**Phase 3 (Months 9–12, €100–150K):**
- Workplace Accommodation Planner
- Full integration

---

## How to Use This Repository

### Reading the Docs
Each markdown file is **self-contained** but links to related documents. Start with the Quick Start section above, then follow the breadcrumbs.

### For Implementation
- Each module folder contains a **02-TECHNICAL-ARCHITECTURE.md** with tech stack recommendations
- **code/** subdirectories contain Python examples and configuration templates
- **examples/** subdirectories contain real-world scenario data

### For Business Planning
- **08-FINANCIAL-MODELS/** contains 5-year financial projections
- **09-GO-TO-MARKET/** contains launch strategy and partnership templates
- **12-TOOLS-TEMPLATES/** contains business planning templates

### Contributing
This is a **living guide**. If you:
- Build solutions based on this guide → please contribute learnings back
- Find errors or outdated information → submit issues
- Have new examples or case studies → submit pull requests

---

## Legal Notice

**Disclaimer:** This guide provides technical and strategic information for reference purposes. It is **NOT** legal advice, financial advice, or medical advice.

For legal questions about SGB IX, consult with:
- **BAG UB** (Bundesarbeitsgemeinschaft für Unterstützte Beschäftigung)
- **EUTB** (Ergänzende unabhängige Teilhabeberatung)
- **Your local Integrationsamt** (workplace accommodation authority)

---

## License

This repository is licensed under **CC0 1.0 (Public Domain)** / **MIT License**.

You are free to:
- ✅ Read, copy, modify, distribute
- ✅ Use for commercial and non-commercial purposes
- ✅ Build products based on this analysis
- ✅ Translate to other languages

We ask (but don't require) that you:
- 🙏 Credit the original authors if you redistribute
- 🙏 Share improvements back to the community
- 🙏 Link back to this repository

---

## Contact & Support

**Questions or feedback?**
- 📧 Email: [contact info if applicable]
- 🐛 Issues: Use GitHub Issues to report problems
- 💬 Discussions: Use GitHub Discussions for questions
- 🤝 Partnerships: Contact [partnership email]

---

## Recommended Reading Order

### For Everyone (Essential Foundation)
1. [README.md](README.md) (this file)
2. [00-MARKET-ANALYSIS/02-MARKET-GAPS.md](00-MARKET-ANALYSIS/02-MARKET-GAPS.md)
3. [07-LEGAL-COMPLIANCE/01-SGB-IX-OVERVIEW.md](07-LEGAL-COMPLIANCE/01-SGB-IX-OVERVIEW.md)
4. [13-RESOURCES/GLOSSARY.md](13-RESOURCES/GLOSSARY.md)

### For Builders (Product & Technical)
5. [01-PERSONAL-BUDGET-CALCULATOR/01-SPECIFICATION.md](01-PERSONAL-BUDGET-CALCULATOR/01-SPECIFICATION.md)
6. [01-PERSONAL-BUDGET-CALCULATOR/02-TECHNICAL-ARCHITECTURE.md](01-PERSONAL-BUDGET-CALCULATOR/02-TECHNICAL-ARCHITECTURE.md)
7. [02-JOB-CARVING-AI/01-SPECIFICATION.md](02-JOB-CARVING-AI/01-SPECIFICATION.md)
8. [03-AI-RIGHTS-CONSULTANT/01-SPECIFICATION.md](03-AI-RIGHTS-CONSULTANT/01-SPECIFICATION.md)

### For Business/Investors
9. [08-FINANCIAL-MODELS/01-REVENUE-PROJECTIONS.md](08-FINANCIAL-MODELS/01-REVENUE-PROJECTIONS.md)
10. [09-GO-TO-MARKET/01-LAUNCH-STRATEGY.md](09-GO-TO-MARKET/01-LAUNCH-STRATEGY.md)
11. [00-MARKET-ANALYSIS/03-COMPETITIVE-LANDSCAPE.md](00-MARKET-ANALYSIS/03-COMPETITIVE-LANDSCAPE.md)

### For Policy Makers
12. [07-LEGAL-COMPLIANCE/05-LAENDER-VARIATIONS.md](07-LEGAL-COMPLIANCE/05-LAENDER-VARIATIONS.md)
13. [09-GO-TO-MARKET/05-REGULATORY-APPROVAL-PATH.md](09-GO-TO-MARKET/05-REGULATORY-APPROVAL-PATH.md)

---

**Last Updated:** December 2026 | **Version:** 1.0 | **Status:** Active

