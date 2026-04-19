# Product Requirements Document (PRD) — MediTriageAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Status** | In Review |
| **Date** | April 2026 |
| **Owner** | AI Product Manager |

---

## 1. Purpose

This PRD defines the functional and non-functional requirements for MediTriageAI. It serves as the primary engineering contract and source of truth for all design, development, and QA activities.

---

## 2. Product Vision

> "Every patient gets the right level of care, instantly — no matter how crowded the waiting room is."

MediTriageAI eliminates triage bottlenecks by automating the initial patient assessment, ensuring critical cases are escalated immediately and non-urgent cases are routed to appropriate, lower-cost care settings.

---

## 3. User Roles

| Role | Description |
|------|-------------|
| **Patient** | Submits symptoms via self-service kiosk or mobile app |
| **Triage Nurse** | Reviews AI classification, overrides if needed, confirms routing |
| **ED Physician** | Views differential suggestions and intake summary |
| **Hospital Admin** | Configures system settings, reviews audit logs |
| **System Integrator** | Manages EHR connections and API configuration |

---

## 4. Functional Requirements

### 4.1 Symptom Intake
| ID | Requirement |
|----|-------------|
| FR-001 | System shall support conversational symptom intake via text and voice |
| FR-002 | System shall support 15 languages at launch |
| FR-003 | System shall collect: chief complaint, symptom duration, severity (1–10 scale), relevant history |
| FR-004 | System shall ask dynamic follow-up questions based on initial symptom input |
| FR-005 | System shall complete intake in ≤3 minutes for 90% of patients |

### 4.2 Triage Classification
| ID | Requirement |
|----|-------------|
| FR-010 | System shall classify each patient into one of 5 urgency levels (ESI-aligned) |
| FR-011 | System shall display urgency level with color-coded badge (Red/Orange/Yellow/Green/Blue) |
| FR-012 | System shall surface the top 3 contributing factors for every classification |
| FR-013 | System shall flag sentinel symptom combinations (e.g., chest pain + diaphoresis + age >50) with a mandatory nurse acknowledgement prompt before any routing executes |
| FR-014 | System shall log every classification event with timestamp, inputs, output, and model version |

### 4.3 Routing
| ID | Requirement |
|----|-------------|
| FR-020 | System shall route Level 1–2 patients to ED with immediate nurse alert |
| FR-021 | System shall route Level 3 patients to ED or urgent care based on configurable hospital policy |
| FR-022 | System shall route Level 4–5 patients to telehealth or self-care pathway |
| FR-023 | System shall allow triage nurses to override any routing decision |
| FR-024 | All overrides shall be logged with nurse ID, reason, and timestamp |

### 4.4 Clinical Staff Dashboard
| ID | Requirement |
|----|-------------|
| FR-030 | Dashboard shall display all active patients sorted by urgency level |
| FR-031 | Dashboard shall update in real time (≤2 second latency) |
| FR-032 | Dashboard shall display intake summary, classification, top contributing factors, and differential suggestions per patient |
| FR-033 | Dashboard shall support custom alert thresholds per nurse workstation |

### 4.5 EHR Integration
| ID | Requirement |
|----|-------------|
| FR-040 | System shall integrate with Epic and Cerner via FHIR R4 |
| FR-041 | System shall pre-populate intake with available patient history from EHR |
| FR-042 | System shall write completed triage record back to EHR within 60 seconds of completion |

---

## 5. Non-Functional Requirements

| ID | Category | Requirement |
|----|----------|-------------|
| NFR-001 | Performance | Symptom intake processing: ≤3 seconds end-to-end |
| NFR-002 | Performance | Dashboard real-time update latency: ≤2 seconds |
| NFR-003 | Accuracy | AI classification concordance with senior nurse: ≥92% |
| NFR-004 | Safety | Critical misclassification rate (Level 1 → non-emergency): 0% |
| NFR-005 | Availability | System uptime: ≥99.9% (measured monthly) |
| NFR-006 | Security | All PHI encrypted at rest (AES-256) and in transit (TLS 1.3) |
| NFR-007 | Compliance | HIPAA-compliant data handling across all components |
| NFR-008 | Scalability | Support concurrent intake sessions: up to 500 per hospital |
| NFR-009 | Auditability | Full audit trail retained for minimum 7 years |
| NFR-010 | Explainability | Every classification must surface ≥3 human-readable contributing factors |

---

## 6. Integration Requirements

| System | Integration Type | Protocol |
|--------|-----------------|----------|
| Epic EHR | Bidirectional | FHIR R4 REST API |
| Cerner EHR | Bidirectional | FHIR R4 REST API |
| Hospital kiosk hardware | Unidirectional (intake) | Web browser / PWA |
| Mobile app | Unidirectional (intake) | REST API |
| AWS HealthLake | Data storage | Native AWS SDK |

---

## 7. UI Requirements

- Interface must meet WCAG 2.1 AA accessibility standards
- Patient-facing UI: large touch targets (≥44px), high contrast mode, font size ≥16px
- Clinical dashboard: optimized for 27" monitors at nursing stations
- Mobile responsive for tablet use by bedside nurses

---

## 8. Localization Requirements

Launch languages: English, Spanish, French, Mandarin, Cantonese, Arabic, Hindi, Portuguese, Russian, Japanese, Korean, Vietnamese, Tagalog, Haitian Creole, Somali.

---

## 9. Acceptance Criteria Summary

All requirements marked FR-013 (sentinel symptom override) and NFR-004 (zero critical misclassification) are classified as **P0 — Release Blockers**. GA cannot proceed if either criterion is not met.

---

## 10. Out of Scope

- Diagnostic imaging AI
- Automated prescription generation
- Billing, insurance, or claims processing
- Post-discharge care management
