# Product Roadmap — MediTriageAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Timeline** | 14 Months |
| **Start Date** | May 2026 |
| **GA Target** | June 2027 |

---

## Strategic Objectives (OKRs)

### Q3 2026 (Months 1–6)
- **O:** Establish a production-ready ML triage classification engine
  - KR1: Achieve ≥85% concordance on retrospective dataset of 500K cases by Month 6
  - KR2: Complete FHIR R4 integration with Epic and Cerner test environments by Month 6
  - KR3: Complete HIPAA compliance architecture review with zero critical gaps

### Q4 2026 (Months 7–9)
- **O:** Validate clinical safety and usability with real patients and nurses
  - KR1: Onboard 2 pilot hospital systems into closed beta by Month 7
  - KR2: Complete 90-day beta with zero critical misclassification incidents
  - KR3: Achieve clinical staff NPS ≥35 in beta feedback surveys

### Q1 2027 (Months 10–12)
- **O:** Achieve regulatory readiness and limited GA
  - KR1: Clinical validation report approved by medical advisory board by Month 11
  - KR2: SOC 2 Type II audit initiated by Month 12
  - KR3: Limited GA with 5 health systems signed by Month 12

### Q2 2027 (Months 13–14)
- **O:** Scale to full GA and establish commercial momentum
  - KR1: 15 health systems live or contracted by Month 14
  - KR2: ≥35% reduction in triage-to-provider time measured across pilot sites
  - KR3: Zero P0 production incidents in first 60 days of full GA

---

## Phase 1: Discovery & Architecture (Months 1–2)

| Milestone | Owner | Due |
|-----------|-------|-----|
| Stakeholder interviews (20 nurses, 10 physicians) | PM + UX Researcher | Month 1, Week 2 |
| Competitive landscape analysis | PM | Month 1, Week 3 |
| Clinical advisory board formed (3 physicians) | Clinical Informatics Specialist | Month 1, Week 4 |
| System architecture document finalized | ML Lead + DevSecOps | Month 2, Week 2 |
| Data licensing agreements signed (ICD-10, SNOMED-CT) | Legal + PM | Month 2, Week 3 |
| HIPAA baseline architecture review | Compliance Counsel | Month 2, Week 4 |
| **Gate 0: Charter approved, architecture signed off** | All Sponsors | Month 2, Week 4 |

---

## Phase 2: Core ML & EHR Integration (Months 3–6)

| Milestone | Owner | Due |
|-----------|-------|-----|
| Training data pipeline operational (500K cases) | Data Engineer | Month 3, Week 3 |
| NLP intake model v1 deployed to dev environment | ML Engineer (NLP) | Month 4, Week 2 |
| Classification model v1 training complete | ML Engineer (Classification) | Month 4, Week 4 |
| Sentinel symptom override rules hard-coded | ML Engineer + Clinical Advisor | Month 5, Week 1 |
| FHIR R4 Epic integration (read/write) complete | Full-Stack Engineer | Month 5, Week 3 |
| FHIR R4 Cerner integration complete | Full-Stack Engineer | Month 6, Week 1 |
| Clinical dashboard v1 deployed to staging | Full-Stack Engineer + UX | Month 6, Week 2 |
| **Gate 1: ≥85% concordance on retrospective dataset** | ML Lead | Month 6, Week 4 |

> **Gate 1 Failure Plan:** If concordance is <85%, activate LightGBM ensemble fallback (pre-built in parallel from Month 4 per Risk R-17 mitigation). Target 2-week remediation sprint before re-evaluation.

---

## Phase 3: Closed Beta (Months 7–9)

| Milestone | Owner | Due |
|-----------|-------|-----|
| Pilot Hospital A onboarded (urban Level 1 trauma center) | Solutions Engineer | Month 7, Week 2 |
| Pilot Hospital B onboarded (suburban urgent care network) | Solutions Engineer | Month 7, Week 4 |
| Shadow-mode deployment (AI runs in parallel, no routing authority) | DevSecOps | Month 8, Week 1 |
| Multilingual support (15 languages) QA complete | QA Engineer | Month 8, Week 3 |
| Voice intake feature launched to beta | ML Engineer (NLP) | Month 8, Week 4 |
| Mobile self-service intake launched to beta | Full-Stack Engineer | Month 9, Week 1 |
| Beta feedback collected (nurses, physicians, patients) | UX Researcher | Month 9, Week 3 |
| **Gate 2: 90-day beta complete, zero critical misclassifications** | PM + Clinical Advisor | Month 9, Week 4 |

---

## Phase 4: Clinical Validation & Regulatory Review (Months 10–11)

| Milestone | Owner | Due |
|-----------|-------|-----|
| Retrospective validation study complete (10K cases) | Clinical Informatics Specialist | Month 10, Week 2 |
| Prospective shadow-mode validation report complete | Clinical Informatics Specialist | Month 10, Week 4 |
| FDA pre-submission inquiry filed (if applicable) | Compliance Counsel | Month 10, Week 4 |
| Medical advisory board review session | PM + Clinical Board | Month 11, Week 2 |
| SOC 2 Type II audit preparation initiated | DevSecOps | Month 11, Week 3 |
| **Gate 3: Medical advisory board GA approval** | Medical Advisory Board | Month 11, Week 4 |

---

## Phase 5: Limited GA & Full GA (Months 12–14)

| Milestone | Owner | Due |
|-----------|-------|-----|
| Limited GA: 5 health systems (contract + onboarding) | PM + Solutions Engineer | Month 12, Week 4 |
| Continuous retraining pipeline operational | ML Engineer | Month 12, Week 2 |
| SOC 2 Type II certification achieved | DevSecOps | Month 13, Week 4 |
| Full GA launch (public availability) | PM + Marketing | Month 13, Week 4 |
| First 15 health systems live or contracted | Sales + Solutions Eng | Month 14, Week 4 |

---

## Feature Prioritization (RICE Summary)

| Feature | Reach | Impact | Confidence | Effort | RICE Score |
|---------|-------|--------|------------|--------|------------|
| Urgency classification (5-level) | 10 | 3 | 100% | 2 | 15.0 |
| Sentinel symptom override | 7 | 3 | 100% | 1 | 21.0 |
| Clinical dashboard real-time | 8 | 3 | 90% | 3 | 7.2 |
| EHR integration (Epic/Cerner) | 9 | 2 | 80% | 5 | 2.9 |
| Multilingual support (15 lang) | 6 | 2 | 90% | 4 | 2.7 |
| Voice intake | 5 | 2 | 80% | 3 | 2.7 |
| Mobile self-service intake | 7 | 2 | 85% | 3 | 3.9 |
| Differential diagnosis suggestions | 8 | 2 | 75% | 4 | 3.0 |

---

## Dependency Map

```
[Training Data Pipeline] ──► [ML Classification Model] ──► [Gate 1] ──► [Beta Deployment]
                                       │
                              [Sentinel Override Rules]
                                       
[FHIR Integration] ──────────────────────────────────────► [EHR Pre-population]

[Clinical Dashboard] ──────────────────────────────────► [Pilot Hospital Onboarding]

[Retrospective Validation] ──► [Prospective Validation] ──► [Gate 3] ──► [GA]
```
