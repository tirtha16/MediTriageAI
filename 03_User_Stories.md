# User Stories & Acceptance Criteria — MediTriageAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Total Stories** | 89 across 6 epics |
| **Date** | April 2026 |

---

## Epic Overview

| Epic | Name | Story Count |
|------|------|-------------|
| EP-01 | Symptom Intake | 18 |
| EP-02 | Triage Classification | 16 |
| EP-03 | Clinical Staff Dashboard | 14 |
| EP-04 | EHR Integration | 12 |
| EP-05 | Admin & Audit | 15 |
| EP-06 | Patient Self-Service | 14 |

---

## EP-01: Symptom Intake

### SI-001
**As a** patient at an ED kiosk,  
**I want to** describe my symptoms in my own words,  
**So that** I don't need to navigate complex medical terminology.

**Acceptance Criteria:**
- Given a patient begins intake, When they type or speak their chief complaint, Then the system must accept free-form natural language input without requiring structured fields
- Given a patient enters a chief complaint, Then the system must ask at least 2 and no more than 8 dynamic follow-up questions based on the complaint
- Given a patient completes intake, Then the system must display a summary for confirmation before submission

**Priority:** P0 | **Estimate:** 5 pts

---

### SI-002
**As a** non-English-speaking patient,  
**I want to** complete intake in my preferred language,  
**So that** I can accurately describe my symptoms without a translator.

**Acceptance Criteria:**
- Given a patient selects a language from the 15 supported options, When they proceed through intake, Then all system text, prompts, and responses must appear in the selected language
- Given a non-English submission, Then NLP processing must handle the language natively without machine-translation intermediary

**Priority:** P0 | **Estimate:** 8 pts

---

### SI-003
**As a** patient with limited mobility,  
**I want to** complete my intake via voice,  
**So that** I don't need to type while in pain or distress.

**Acceptance Criteria:**
- Given voice mode is selected, When a patient speaks, Then the system must transcribe speech with ≥95% accuracy for the 15 supported languages
- Given a transcription error is detected (confidence <80%), Then the system must display the transcription and ask the patient to confirm or correct it

**Priority:** P1 | **Estimate:** 8 pts

---

## EP-02: Triage Classification

### TC-001
**As a** triage nurse,  
**I want to** see an AI-generated urgency level for each patient immediately after intake,  
**So that** I can prioritize my queue without reading full transcripts.

**Acceptance Criteria:**
- Given a patient completes intake, When the data is submitted, Then the system must display a 5-level urgency classification within 3 seconds
- Then the classification must include a color-coded badge (Level 1: Red, Level 2: Orange, Level 3: Yellow, Level 4: Green, Level 5: Blue)
- Then the top 3 contributing factors must be displayed in plain English alongside the badge

**Priority:** P0 | **Estimate:** 13 pts

---

### TC-014 *(Critical Safety Story)*
**As a** triage coordinator,  
**I want** the AI to flag any patient whose symptoms match a high-acuity sentinel pattern,  
**So that** the system cannot silently route a potential critical patient to a low-urgency pathway.

**Acceptance Criteria:**
- Given a patient submits symptoms matching ≥2 high-acuity sentinel combinations (e.g., chest pain + diaphoresis + age >50; altered consciousness + fever + stiff neck; sudden severe headache + vision changes), When the classification engine processes the intake, Then the UI must display a Level 1 alert requiring nurse acknowledgement before any routing action executes
- Then the alert event must be logged to the audit trail within 500ms
- Then the system must prevent any routing action until the nurse acknowledgement is recorded
- Given a nurse acknowledges and overrides downward (e.g., classifies as Level 3), Then the override must be flagged for quality review within 24 hours

**Priority:** P0 | **Estimate:** 13 pts

---

### TC-009
**As a** triage nurse,  
**I want to** override any AI classification,  
**So that** I retain final clinical authority over patient routing.

**Acceptance Criteria:**
- Given a classification is displayed, When a nurse selects "Override," Then the system must present a reason dropdown (Clinical Judgment, Patient Appearance, Additional Information, Other) plus a free-text field
- Then the override must be saved with nurse ID, original AI classification, new classification, reason, and timestamp
- Then the dashboard must visually distinguish overridden classifications from AI-original classifications

**Priority:** P0 | **Estimate:** 5 pts

---

## EP-03: Clinical Staff Dashboard

### CD-001
**As a** charge nurse,  
**I want to** see all active patients sorted by urgency level in a single view,  
**So that** I can manage my entire department's patient flow at a glance.

**Acceptance Criteria:**
- Given patients are in the intake queue, When a nurse opens the dashboard, Then patients must be sorted by urgency level (Level 1 first) by default
- Then the list must refresh in real time with ≤2 second latency as new intakes complete
- Then each patient row must display: urgency badge, patient name/ID, chief complaint summary, time since intake, and routing status

**Priority:** P0 | **Estimate:** 8 pts

---

### CD-007
**As an** ED physician,  
**I want to** see differential diagnosis suggestions before I walk into a patient room,  
**So that** I can mentally prepare and order relevant tests proactively.

**Acceptance Criteria:**
- Given a patient is classified, When a physician opens the patient detail view, Then the system must display up to 5 differential diagnoses ranked by probability
- Then each differential must include the supporting symptom evidence from the patient's intake
- Then differentials must be clearly labelled "AI-Assisted — Not a Diagnosis" to maintain clinical accountability

**Priority:** P1 | **Estimate:** 8 pts

---

## EP-04: EHR Integration

### EHR-001
**As a** triage nurse,  
**I want** the system to pre-populate patient intake with their existing EHR data,  
**So that** returning patients don't repeat information they've already provided.

**Acceptance Criteria:**
- Given a patient is identified (via MRN or date of birth + name), When intake begins, Then the system must retrieve and pre-populate: known allergies, active medications, relevant medical history, last visit summary
- Then all pre-populated fields must be visually marked as "From your medical record" and allow patient correction
- Given EHR lookup fails or times out (>5 seconds), Then intake must proceed without pre-population and log the failure

**Priority:** P1 | **Estimate:** 13 pts

---

## EP-05: Admin & Audit

### AA-001
**As a** hospital compliance officer,  
**I want** a complete, immutable audit trail of all triage decisions,  
**So that** I can respond to regulatory inquiries and quality reviews.

**Acceptance Criteria:**
- Given any classification, routing, or override event occurs, Then the system must log: event type, patient ID (de-identified), AI inputs and outputs, user ID (if applicable), timestamp, model version
- Then audit logs must be immutable — no edit or delete operations permitted
- Then logs must be retained for minimum 7 years and exportable in CSV and JSON formats

**Priority:** P0 | **Estimate:** 8 pts

---

## EP-06: Patient Self-Service

### PS-001
**As a** patient accessing the system via mobile,  
**I want to** complete triage intake before I arrive at the ED,  
**So that** my care team is ready for me when I arrive.

**Acceptance Criteria:**
- Given a patient accesses the mobile intake link, When they complete the intake flow, Then a digital "intake ticket" with QR code must be generated
- Then upon QR scan at the ED front desk, the intake record must appear in the clinical dashboard within 10 seconds
- Then mobile intake must function on iOS 15+ and Android 10+ browsers without requiring app installation

**Priority:** P1 | **Estimate:** 8 pts
