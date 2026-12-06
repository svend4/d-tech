# Implementation Guide: Employer Onboarding Portal
**12-Week MVP | React Frontend + Node.js Backend | AWS Deployment**

---

## 12-Week Development Timeline

### Phase 1: Foundation (Weeks 1-3)

**Week 1: Setup & Auth**
- AWS infrastructure (EKS, RDS, Redis)
- GitHub repo + CI/CD pipeline
- PostgreSQL schema (employers, jobs)
- OAuth 2.0 integration (Google, Microsoft)
- Frontend project init (React + Tailwind)

**Week 2: Job Posting Builder (Part 1)**
- Multi-step form (Basics, Accessibility, Matching)
- Form validation (React Hook Form + Zod)
- Auto-save to localStorage
- Database persistence

**Week 3: Job Posting Builder (Part 2)**
- Job preview (as workers see it)
- Job carving AI integration (API calls)
- Accessibility suggestions (AI-powered)
- Publish endpoint

### Phase 2: Core Features (Weeks 4-6)

**Week 4: Accommodation Calculator**
- Interactive cost estimation tool
- Accommodation database (40+ disability types)
- One-time + monthly cost breakdown
- SGB IX subsidy estimation

**Week 5: Candidate Sourcing**
- Skill Matching Engine integration (API)
- Candidate list display (match score, resume)
- Filter by disability type, skill match, location
- Contact candidate (messaging)

**Week 6: Compliance & ROI**
- Quota tracker (current % vs target)
- ROI dashboard (Recharts visualizations)
- Compliance report generator (PDF)
- SGB IX subsidy opportunity finder

### Phase 3: Polish & Testing (Weeks 7-9)

**Week 7: Employer Onboarding Flow**
- Signup flow (register employer)
- Onboarding checklist
- Dashboard intro tour
- Email notifications (job posted, candidate matched, offer received)

**Week 8: Testing & QA**
- UAT with 10-20 employers
- Bug fixes from UAT feedback
- Performance optimization
- Security audit

**Week 9: Accessibility & Compliance**
- WCAG 2.1 AA testing
- GDPR compliance audit
- SGB IX regulatory check
- Mobile responsiveness

### Phase 4: Launch (Weeks 10-12)

**Week 10: Production Readiness**
- Load testing (100 concurrent employers)
- Failover testing
- Deployment playbook

**Week 11: Staged Launch**
- Canary deploy (10% traffic)
- Monitor metrics
- Gradual rollout (25% → 50% → 75% → 100%)

**Week 12: Post-Launch**
- Monitor production stability
- Collect employer feedback
- Optimize based on usage

---

## Architecture Diagram

```
Employers
   ↓
React Frontend (Tailwind CSS)
   ↓ HTTPS/REST
Express Backend (Node.js)
   ↓
   ├── PostgreSQL (employers, jobs, candidates)
   ├── Redis (session cache)
   ├── Bull Queue (async jobs)
   ├── Job Carving AI (Module 2) [API call]
   ├── Skill Matching Engine (Module 14) [API call]
   └── SendGrid (email notifications)

External Services:
   ├── OAuth 2.0 (Google, Microsoft)
   ├── Leistungsträger APIs (optional)
   └── d-tech core modules
```

---

## Critical Path

**Must Complete for MVP:**
1. ✅ Employer registration + OAuth login (Week 1)
2. ✅ Job posting builder (Weeks 2-3)
3. ✅ Accommodation calculator (Week 4)
4. ✅ Skill Matching Engine integration (Week 5)
5. ✅ Compliance tracker + ROI dashboard (Week 6)
6. ✅ Testing + fixes (Weeks 7-9)

**Nice-to-Have (Post-MVP):**
- Advanced analytics (predictive hiring)
- Leistungsträger direct integration
- Mobile app
- Integration with HR systems (ATS, payroll)

---

## Go/No-Go Criteria

**MVP Go Criteria:**
- Employer signup → job posting → candidate sourcing in <15 minutes
- 20+ employers in beta, >50% completing full flow
- Accommodation calculator accuracy >90% (vs expert review)
- Zero critical security/privacy issues
- 99.5% uptime in staging
- Compliance tracker shows <1% error rate

**MVP No-Go Criteria:**
- Job posting >5 minutes to publish
- Accommodation cost estimates off by >20%
- Security vulnerability in penetration testing
- GDPR compliance gaps
- >1% error rate in compliance reporting

---

## Budget

| Category | Cost |
|----------|------|
| Team (2 FE, 2 BE, 1 DevOps, 1 QA, PM/Design) | €120K |
| Infrastructure (AWS, tools) | €15K |
| Testing/Security tools | €5K |
| Contingency (10%) | €14K |
| **Total** | **€154K** |

---

## Success Metrics

| Metric | Target |
|--------|--------|
| Employer signups | 50+ |
| Job postings | 100+ |
| Jobs filled by disabled workers | 20+ |
| Accommodation calculator usage | >50% of jobs |
| Compliance tracker adoption | >30% of employers |
| Employer NPS | >50 |
| Average time-to-hire reduction | 30% |
| SGB IX subsidy capture | €50K+ |

---

## Key Risks & Mitigation

**Risk 1: Accommodation calculator accuracy**
- Mitigation: Have disability experts review 50+ test cases before launch

**Risk 2: Job carving AI integration complexity**
- Mitigation: Start with simple API calls, iterate on complexity

**Risk 3: Employer adoption slow**
- Mitigation: Get 5-10 early adopter employers, generate case studies

**Risk 4: Compliance rules change**
- Mitigation: Keep accommodation database versioned, quick update process

---

## Conclusion

12-week timeline is achievable with experienced team. MVP focuses on core employer needs: post jobs, estimate costs, source candidates, track compliance. Post-MVP roadmap includes advanced analytics, integrations, mobile.

