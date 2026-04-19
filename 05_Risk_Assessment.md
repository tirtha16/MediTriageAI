# Risk Assessment & Mitigation Register — MediTriageAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Total Risks Identified** | 22 |
| **Review Cadence** | Monthly (full team) + Weekly (watch list items) |
| **Date** | April 2026 |

---

## Risk Scoring Matrix

| Score | Probability | Impact |
|-------|-------------|--------|
| 1 | Rare (<5%) | Negligible |
| 2 | Unlikely (5–20%) | Minor |
| 3 | Possible (20–50%) | Moderate |
| 4 | Likely (50–80%) | Major |
| 5 | Almost Certain (>80%) | Critical |

**Risk Score = Probability × Impact**  
**Escalation threshold: Score ≥12 → Executive sponsor notification required**

---

## Watch List (Score ≥ 12)

### R-04 — Clinical Safety: Critical Misclassification

| Field | Detail |
|-------|--------|
| **Category** | Clinical Safety |
| **Description** | AI model produces a false low-urgency classification for a Level 1 patient (e.g., STEMI patient sent to self-care pathway) |
| **Probability** | 2 — Unlikely |
| **Impact** | 5 — Critical |
| **Risk Score** | 10 (escalated to watch list due to catastrophic nature) |
| **DRI** | Clinical Informatics Specialist |
| **Status** | Active — Monitoring |

**Mitigation:**
1. Sentinel symptom override rules hard-coded as non-ML deterministic logic (not subject to model variance)
2. All Level 1 and Level 2 classifications require mandatory nurse acknowledgement before routing executes
3. Continuous post-deployment monitoring: any nurse downward override (Level 1→2 or lower) triggers automatic quality review within 24 hours
4. Clinical validation protocol specifically tests all 47 sentinel symptom combinations before GA

**Contingency:** If a critical misclassification occurs in beta, immediately suspend AI routing authority (system reverts to nurse-only triage), convene clinical advisory board within 48 hours, and conduct full incident investigation before resuming AI-assisted routing.

---

### R-11 — Regulatory: FDA Class II Device Classification

| Field | Detail |
|-------|--------|
| **Category** | Regulatory |
| **Description** | FDA determines MediTriageAI constitutes a Class II medical device requiring 510(k) clearance, delaying GA by 6–12 months and adding ~$500K in regulatory costs |
| **Probability** | 3 — Possible |
| **Impact** | 4 — Major |
| **Risk Score** | 12 |
| **DRI** | HIPAA Compliance Counsel |
| **Status** | Active — Monitoring |

**Mitigation:**
1. Engage FDA pre-submission program (Q-Sub) in Month 3 to obtain informal guidance before product launch
2. Legal counsel reviews predicate device landscape (CDS Hook software, symptom checkers) to assess exemption eligibility
3. Product is explicitly designed as "clinical decision support" (not diagnosis) — all outputs labelled accordingly
4. Contingency roadmap prepared that removes routing functionality and repositions as "nurse assistance tool" to qualify for CDS exemption under 21st Century Cures Act

**Contingency:** If FDA requires 510(k), pursue de novo classification with emphasis on the nurse-in-the-loop design. Maintain Limited GA under research use authorization while clearance is pursued.

---

### R-17 — Data: Pilot Hospital Training Data Unavailability

| Field | Detail |
|-------|--------|
| **Category** | Data |
| **Description** | Pilot hospitals are unable to execute Business Associate Agreements (BAAs) and provide de-identified training data in time for the Month 6 ML gate |
| **Probability** | 3 — Possible |
| **Impact** | 4 — Major |
| **Risk Score** | 12 |
| **DRI** | AI Product Manager |
| **Status** | Active — Monitoring |

**Mitigation:**
1. Begin BAA negotiation with 5 candidate hospitals in Month 1 (3x redundancy)
2. Identify 3 alternative data sources from Month 2: MIMIC-IV ED dataset (public), CMS claims data, synthetic data generation via clinical simulation
3. Minimum viable training dataset defined at 200K cases (reduced from 500K) for Gate 1 if hospital data is delayed
4. Synthetic data augmentation pipeline built in parallel from Month 3

---

## Full Risk Register

| ID | Risk | Category | P | I | Score | DRI | Status |
|----|------|----------|---|---|-------|-----|--------|
| R-01 | NLP model underperforms on medical jargon from non-English speakers | Technical | 3 | 3 | 9 | ML Engineer (NLP) | Monitoring |
| R-02 | EHR vendor API changes break FHIR integration post-launch | Technical | 2 | 3 | 6 | Full-Stack Engineer | Accepted |
| R-03 | Voice recognition accuracy <95% for elderly patients | Technical | 3 | 2 | 6 | ML Engineer (NLP) | Monitoring |
| R-04 | Critical misclassification event | Clinical Safety | 2 | 5 | 10 | Clinical Informatics | Watch List |
| R-05 | Nurse resistance to AI-assisted triage (change management failure) | Organizational | 3 | 3 | 9 | UX Researcher + PM | Monitoring |
| R-06 | AWS HealthLake PHI data breach | Security | 1 | 5 | 5 | DevSecOps | Accepted |
| R-07 | HIPAA violation due to improper de-identification of training data | Compliance | 2 | 5 | 10 | Compliance Counsel | Monitoring |
| R-08 | Model concordance fails to reach 85% at Gate 1 | Technical | 3 | 4 | 12 | ML Lead | Watch List |
| R-09 | Pilot hospital withdraws from beta mid-program | Commercial | 2 | 3 | 6 | PM | Accepted |
| R-10 | Kiosk hardware incompatibility with PWA intake app | Technical | 2 | 2 | 4 | Full-Stack Engineer | Accepted |
| R-11 | FDA Class II device classification | Regulatory | 3 | 4 | 12 | Compliance Counsel | Watch List |
| R-12 | Competing product from Epic launches native triage AI | Competitive | 2 | 3 | 6 | PM | Monitoring |
| R-13 | Budget overrun due to extended clinical validation | Financial | 3 | 3 | 9 | PM + CFO | Monitoring |
| R-14 | Key ML engineer departure mid-project | Personnel | 2 | 4 | 8 | PM | Monitoring |
| R-15 | Multilingual NLP quality below threshold for 3+ languages | Technical | 3 | 3 | 9 | ML Engineer | Monitoring |
| R-16 | Dashboard latency exceeds 2 seconds under peak load (500 concurrent) | Performance | 2 | 3 | 6 | DevSecOps | Accepted |
| R-17 | Pilot hospital training data unavailability | Data | 3 | 4 | 12 | PM | Watch List |
| R-18 | Medical advisory board rejects GA approval at Gate 3 | Clinical | 2 | 5 | 10 | Clinical Informatics | Monitoring |
| R-19 | Patient privacy advocacy groups campaign against AI triage | Reputational | 2 | 3 | 6 | PM + Legal | Accepted |
| R-20 | SNOMED-CT license cost increase mid-project | Financial | 1 | 2 | 2 | PM | Accepted |
| R-21 | Scope creep from pilot hospitals requesting custom features | Scope | 4 | 2 | 8 | PM | Monitoring |
| R-22 | Audit trail storage costs exceed budget at scale | Financial | 2 | 2 | 4 | DevSecOps | Accepted |

---

## Escalation Log

| Date | Risk ID | Issue | Action Taken | Resolved |
|------|---------|-------|--------------|----------|
| — | — | — | — | — |

*To be maintained throughout the project lifecycle.*
