# Communication Plan — MediTriageAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Date** | April 2026 |
| **Owner** | AI Product Manager |

---

## 1. Stakeholder Matrix

| Stakeholder | Role | Communication Need | Preferred Channel | Frequency |
|-------------|------|-------------------|-------------------|-----------|
| Chief Medical Officer | Executive Sponsor | Strategic decisions, clinical safety updates, milestone approvals | In-person meeting + email summary | Monthly |
| CTO | Executive Sponsor | Technical delivery status, architecture decisions, infrastructure costs | Slack + email | Monthly |
| CFO | Budget Authority | Budget burn rate, forecasted overruns, ROI projections | Email dashboard | Monthly |
| Clinical Advisory Board | Validation Authority | Validation methodology, model performance, safety findings | Video call + formal report | Phase gates only |
| Pilot Hospital Clinical Champions | Partner | Product updates, known issues, upcoming features, feedback solicitation | Email + Confluence | Biweekly |
| Pilot Hospital IT Leads | Technical Partner | Integration status, API changes, downtime notices | Email + Slack shared channel | Weekly during onboarding |
| Engineering Team | Internal | Sprint goals, blockers, technical decisions | Jira + Slack + weekly sync | Daily (async) + Weekly (sync) |
| QA Team | Internal | Test coverage, bug status, release criteria | Jira + Slack | Weekly |
| Compliance Counsel | Internal | Regulatory developments, HIPAA audit status | Email + monthly review | Monthly |
| DevSecOps | Internal | Infrastructure status, security incidents, SOC 2 audit progress | Slack + PagerDuty | On-event + Weekly |

---

## 2. Communication Cadence Calendar

### Daily
- **Async standup** — Engineering team posts in #medtriage-standup Slack channel: What I did yesterday / What I'm doing today / Any blockers
- **PagerDuty alerts** — DevSecOps on-call notified of any P0/P1 production issues

### Weekly
- **Sprint planning** (every 2 weeks, alternating with sprint review) — PM + Engineering Lead + QA Lead — 60 minutes — Jira board
- **Sprint review & retrospective** (every 2 weeks) — Full team — 90 minutes — Zoom
- **Pilot hospital IT sync** (during onboarding phases) — Solutions Engineer + Hospital IT — 30 minutes — Zoom

### Biweekly
- **Pilot hospital clinical champion update** — PM emails clinical champions using Template COM-03
  - Contents: Changelog for past 2 weeks, known issues and workarounds, upcoming features, action items

### Monthly
- **Executive health dashboard** — PM distributes to CMO, CTO, CFO using Template COM-01
  - Contents: RAG status (Red/Amber/Green) per milestone, key metrics vs. targets, budget burn vs. plan, top 3 risks, decisions needed
- **Risk register review** — PM + all DRIs — 30 minutes — Zoom
- **Compliance update** — Compliance Counsel + PM — 30 minutes — standing meeting

### Phase Gate Only
- **Medical Advisory Board briefing** — PM + Clinical Informatics Specialist + Clinical Board — 2 hours — formal presentation at Gates 1, 2, and 3

---

## 3. Communication Templates

### Template COM-01: Monthly Executive Health Dashboard

```
Subject: MediTriageAI — Monthly Status | [Month] [Year]

OVERALL STATUS: [GREEN / AMBER / RED]

MILESTONE STATUS
| Milestone         | Due     | Status  | Notes |
|-------------------|---------|---------|-------|
| [milestone]       | [date]  | [RAG]   | [note]|

KEY METRICS (this month)
- Model concordance: [X]% (target: 85%)
- Beta incidents: [X] (target: 0)
- Budget burn: $[X] of $2.4M ([X]%)

TOP 3 RISKS
1. [Risk] — [RAG] — [mitigation status]
2. ...
3. ...

DECISIONS NEEDED FROM SPONSORS
1. [Decision + deadline]

NEXT MILESTONE: [milestone] — [date]
```

---

### Template COM-03: Biweekly Pilot Hospital Update

```
Subject: MediTriageAI Pilot Update — [Date Range]

Hi [Clinical Champion Name],

WHAT'S NEW
- [Feature or fix 1]
- [Feature or fix 2]

KNOWN ISSUES
- [Issue + workaround if available]

COMING NEXT 2 WEEKS
- [Upcoming feature/change]

ACTION ITEMS FOR YOUR TEAM
- [Any items needed from hospital side]

FEEDBACK REQUEST
[Link to 3-question feedback survey]

Questions? Reply to this email or reach [PM Name] at [contact].
```

---

### Template COM-07: Risk Escalation Memo (Score ≥ 12)

```
Subject: ESCALATION — MediTriageAI Risk [R-XX]: [Risk Name]

TO: [Executive Sponsors]
FROM: [PM Name]
DATE: [Date]
PRIORITY: HIGH — Decision required within [X] business days

SITUATION
[2-sentence description of the risk that has materialized or escalated]

IMPACT
- On timeline: [X weeks/months delay]
- On budget: [$X impact]
- On clinical safety: [impact if applicable]

OPTIONS
Option A: [Description] — Pros: / Cons: / Cost: / Timeline impact:
Option B: [Description] — Pros: / Cons: / Cost: / Timeline impact:

RECOMMENDATION
[PM's recommended option with rationale]

DECISION NEEDED BY: [Date]
```

---

## 4. Escalation Path

```
Issue Level          → First Contact        → Escalation 1          → Escalation 2
─────────────────────────────────────────────────────────────────────────────────
P0 Clinical Safety   → PM (immediate)       → CMO (within 1 hour)   → Full board (within 24h)
P0 Security/PHI      → DevSecOps (immediate)→ CTO + Legal (1 hour)  → CMO + CFO (24h)
Schedule Slip >2wks  → PM                   → CTO (within 48h)      → CMO if clinical impact
Budget Overrun >10%  → PM                   → CFO (within 48h)      → All sponsors
Regulatory Change    → Compliance Counsel   → PM + Legal (24h)      → CMO + CTO (48h)
```

---

## 5. Artifact Repository

| Artifact | Location | Access Level |
|----------|----------|-------------|
| All project documentation | Confluence: /MediTriageAI/ | Internal team |
| Pilot hospital shared docs | Confluence: /MediTriageAI/PilotPartners/ | Internal + hospital champions |
| Audit trail and logs | AWS CloudWatch + S3 (encrypted) | Compliance + DevSecOps only |
| Executive dashboards | Confluence: /MediTriageAI/Executive/ | Sponsors + PM |
| Clinical validation reports | Confluence: /MediTriageAI/ClinicalValidation/ | Internal + Advisory Board |
