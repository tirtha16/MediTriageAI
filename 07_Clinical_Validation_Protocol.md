# Clinical Validation Protocol — MediTriageAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Status** | Draft — Pending Advisory Board Review |
| **Date** | April 2026 |
| **Authors** | Clinical Informatics Specialist, Nurse Validation Advisor |

---

## 1. Purpose

This protocol defines the scientific methodology used to evaluate whether MediTriageAI's classification accuracy meets the clinical safety standards required for deployment. The validation findings will be reviewed by the medical advisory board at Gate 3 (Month 11) and constitute the primary evidence package for regulatory review if required.

---

## 2. Validation Objectives

1. Demonstrate that MediTriageAI achieves ≥92% concordance with senior nurse triage decisions on retrospective cases
2. Demonstrate a critical misclassification rate of 0% on sentinel symptom cases in retrospective data
3. Demonstrate that MediTriageAI's prospective shadow-mode classifications match nurse decisions at ≥90% in real clinical settings
4. Identify failure modes and edge cases that require mitigation before GA

---

## 3. Phase 1: Retrospective Validation

### 3.1 Dataset
- **Source:** De-identified ED triage records from 2 hospital systems
- **Size:** 10,000 cases (stratified by urgency level: 2,000 per ESI level)
- **Gold Standard:** Documented final nurse triage decision + patient outcome (admitted, discharged, transferred, ICU)
- **Time Period:** Cases from January 2023 – December 2024 (to avoid training data overlap)

### 3.2 Methodology
1. De-identify all cases per HIPAA Safe Harbor standard (18 PHI identifiers removed)
2. Extract: chief complaint text, intake responses, demographic data (age band, sex), relevant history flags
3. Run each case through MediTriageAI classification engine (model version locked at Gate 1 release)
4. Record AI classification, top 3 contributing factors, and confidence score for each case
5. Compare AI classification against nurse gold standard

### 3.3 Blinded Adjudication Panel
For any case where AI and nurse disagree:
- 3 board-certified emergency physicians review the case independently (blinded to each other's assessments)
- Majority panel verdict is used as the final adjudicated classification
- Panel members are compensated at standard expert review rates and have no financial interest in the project

### 3.4 Success Criteria

| Metric | Threshold | Stop Condition |
|--------|-----------|----------------|
| Overall concordance (AI vs. nurse gold standard) | ≥92% | <88%: halt GA planning |
| Level 1–2 concordance | ≥98% | <95%: halt GA planning |
| Critical misclassification (Level 1 → Level 4–5) | 0% | Any occurrence: halt GA planning |
| Concordance on sentinel symptom cases (47 combinations) | 100% | <100%: halt GA planning |

---

## 4. Phase 2: Prospective Shadow-Mode Validation

### 4.1 Design
- **Setting:** Pilot Hospital A (urban Level 1 trauma center) and Pilot Hospital B (suburban urgent care)
- **Duration:** 60 consecutive operating days (approximately Month 8 of the project)
- **Mode:** Shadow — AI generates classifications in parallel with nurse triage, but AI output does NOT influence routing or care decisions during this phase
- **Sample Target:** Minimum 500 complete intake cases per site (1,000 total)

### 4.2 Data Collection
For each prospective case, record:
- AI classification + confidence score + top 3 contributing factors
- Nurse triage classification + time taken
- Any nurse comment noting disagreement with AI suggestion
- Patient disposition outcome (within 24 hours of intake)

### 4.3 Nurse Override Simulation
After each case, the triage nurse completes a 2-minute structured review:
- "Do you agree with the AI classification?" (Yes/No/Partially)
- If No: "What would your classification have been?" (1–5 scale)
- "Were the contributing factors clinically meaningful?" (Yes/No)
- Free-text comments (optional)

### 4.4 Success Criteria

| Metric | Threshold |
|--------|-----------|
| Prospective concordance (AI vs. nurse) | ≥90% |
| Nurse agreement that contributing factors were meaningful | ≥80% |
| Critical misclassification (Level 1 → Level 4–5) | 0% |
| Average intake completion time | ≤3 minutes |

---

## 5. Statistical Analysis Plan

- **Primary endpoint:** Concordance rate, calculated as exact 5-level classification agreement
- **Secondary endpoint:** Adjacent-level agreement (AI within ±1 level of nurse), critical misclassification rate
- **Confidence intervals:** 95% Wilson score interval for all proportion estimates
- **Power calculation:** 10,000 retrospective cases provides >99% power to detect a concordance rate of 92% vs. a null hypothesis of 85% (α = 0.05, two-sided)
- **Subgroup analyses:** By language, age band, chief complaint category, site

---

## 6. Reporting

### Deliverables
1. **Retrospective Validation Report** (Month 10, Week 2): Full statistical analysis, subgroup breakdowns, failure mode taxonomy, adjudication panel findings
2. **Prospective Validation Report** (Month 10, Week 4): Shadow-mode concordance analysis, nurse feedback summary, edge case catalogue
3. **Medical Advisory Board Presentation** (Month 11, Week 2): Executive summary of both reports, go/no-go recommendation, residual risk assessment

### Report Structure
1. Executive Summary
2. Methodology
3. Results (primary + secondary endpoints)
4. Failure Mode Analysis
5. Residual Risk Assessment
6. Recommendations for Clinical Deployment
7. Appendices (raw data tables, adjudication panel individual findings)

---

## 7. Ethics & Governance

- All retrospective data handled under existing hospital IRB approvals and BAA agreements
- Prospective shadow-mode validation classified as quality improvement (QI) activity — IRB exemption applied for at each site
- No patient care decisions are influenced by AI output during Phase 2
- All data stored in encrypted AWS HealthLake environment per Data Governance & Privacy Framework
- Clinical advisors and adjudication panel members have signed conflict-of-interest disclosures
