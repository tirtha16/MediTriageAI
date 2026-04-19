# Project Charter — MediTriageAI

## Document Control

| Field | Detail |
|-------|--------|
| **Project Name** | MediTriageAI |
| **Version** | 1.0 |
| **Status** | Draft — Pending Executive Sign-off |
| **Date** | April 2026 |
| **Owner** | AI Product Manager |

---

## 1. Project Overview

**MediTriageAI** is an AI-powered clinical triage assistant that evaluates patient-reported symptoms in real time, assigns urgency levels using a validated 5-level ESI-aligned scale, and routes patients to the appropriate care pathway (Emergency Department, Urgent Care, Telehealth, or Self-Care).

---

## 2. Problem Statement

Emergency departments globally face chronic overcrowding. A significant proportion of ED visits are non-urgent cases that could be safely handled in lower-acuity settings. Manual triage is time-consuming, subject to human variability, and creates bottlenecks that delay care for genuinely critical patients. Existing digital intake tools are form-based and lack clinical intelligence.

---

## 3. Project Goal

Reduce ED overcrowding by deploying an AI triage assistant that:
- Classifies patient urgency with ≥92% concordance vs. senior nurse decisions
- Deflects 25% of non-urgent ED visits to appropriate lower-acuity pathways
- Reduces average triage-to-provider time by 35%

---

## 4. Scope

### In Scope
- Conversational symptom intake (text and voice, 15 languages)
- Real-time urgency classification (5-level ESI-aligned)
- Differential diagnosis suggestions for clinical staff
- EHR integration (Epic, Cerner, FHIR R4)
- Patient self-service intake (kiosk and mobile)
- Audit trail and explainability layer
- Continuous model retraining pipeline

### Out of Scope
- Diagnostic imaging analysis
- Prescription generation
- Billing and insurance processing
- Post-discharge follow-up care management

---

## 5. Target Audience

| Audience | Role |
|----------|------|
| Hospital systems & urgent care networks | B2B buyers |
| ED nurses & triage coordinators | Primary users |
| Patients | End users (self-service intake) |
| Health insurance payers | Secondary stakeholders |

---

## 6. Success Metrics

| Metric | Target |
|--------|--------|
| Triage concordance (AI vs. senior nurse) | ≥92% |
| Critical misclassification rate | 0% (zero Level 1 patients routed to non-emergency) |
| Reduction in triage-to-provider time | ≥35% within 6 months post-deployment |
| Non-urgent ED visit deflection | 25% within Q1 post-launch |
| Clinical staff NPS | ≥45 |
| HIPAA/SOC 2 Type II certification | Within 12 months of go-live |

---

## 7. Budget

| Category | Allocation |
|----------|------------|
| Personnel (14 months) | $1,600,000 |
| Cloud Infrastructure | $400,000 |
| Third-Party Licenses & APIs | $150,000 |
| Regulatory & Legal | $150,000 |
| QA & Clinical Validation | $100,000 |
| **Total** | **$2,400,000** |

---

## 8. Timeline

| Phase | Duration | Months |
|-------|----------|--------|
| Discovery & Architecture | 2 months | 1–2 |
| Core ML & EHR Integration | 4 months | 3–6 |
| Closed Beta (2 pilot hospitals) | 3 months | 7–9 |
| Clinical Validation & Regulatory Review | 2 months | 10–11 |
| Limited GA (5 health systems) | 1 month | 12 |
| Full GA & Scale | 2 months | 13–14 |

---

## 9. Resources Required

**Personnel**
- 1 AI Product Manager
- 2 ML Engineers (NLP + Classification)
- 1 Clinical Informatics Specialist
- 1 HIPAA Compliance Counsel
- 2 Full-Stack Engineers
- 1 UX Researcher
- 1 Clinical Validation Nurse Advisor
- 1 DevSecOps Engineer

**Tools & Infrastructure**
- AWS HealthLake
- Azure OpenAI Service
- FHIR-compliant API layer
- MLflow (model lifecycle management)
- Figma, Jira, Confluence

**Data**
- De-identified ED triage records (minimum 500K cases)
- ICD-10 taxonomy
- SNOMED-CT clinical terminology
- Patient consent framework

---

## 10. Governance

| Role | Name | Responsibility |
|------|------|----------------|
| Executive Sponsor | Chief Medical Officer | Clinical safety oversight |
| Executive Sponsor | CTO | Technical delivery |
| Budget Authority | CFO | Financial governance |
| Project Owner | AI Product Manager | Day-to-day delivery |

**Go/No-Go Gates:**
- Gate 1 (Month 6): ML model achieves ≥85% concordance on retrospective dataset
- Gate 2 (Month 9): Pilot beta completes with zero critical misclassification incidents
- Gate 3 (Month 11): Clinical validation approved by medical advisory board

---

## 11. Key Risks (Summary)

| Risk | Probability | Impact |
|------|-------------|--------|
| Critical misclassification event | Low | Critical |
| FDA Class II device classification | Medium | High |
| Pilot hospital data unavailability | Medium | High |

---

## 12. Approvals

| Approver | Title | Signature | Date |
|----------|-------|-----------|------|
| | Chief Medical Officer | | |
| | CTO | | |
| | CFO | | |
