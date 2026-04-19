# Data Governance & Privacy Framework — MediTriageAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Status** | Draft — Pending Legal Review |
| **Date** | April 2026 |
| **Owner** | HIPAA Compliance Counsel + DevSecOps Engineer |

---

## 1. Purpose

This framework defines how MediTriageAI handles Protected Health Information (PHI) across its entire data lifecycle — from patient intake through model training to audit archival — ensuring HIPAA compliance, supporting SOC 2 Type II certification, and building the trust of hospital system customers.

---

## 2. Data Classification

| Data Type | Classification | Contains PHI | Examples |
|-----------|---------------|--------------|----------|
| Patient intake responses | PHI — Restricted | Yes | Symptom descriptions, age, sex |
| AI classification output | PHI — Restricted | Yes (linked to patient) | Urgency level, contributing factors |
| Audit trail records | PHI — Restricted | Yes (patient ID) | Override events, routing decisions |
| De-identified training data | Non-PHI — Internal | No (after de-id) | Historical case features |
| System performance metrics | Non-PHI — Internal | No | Model accuracy, latency |
| Aggregated analytics | Non-PHI — Internal | No | Hospital-level trend reports |

---

## 3. HIPAA Compliance Requirements

### 3.1 Administrative Safeguards
- Designated HIPAA Security Officer: Compliance Counsel
- Annual HIPAA training mandatory for all personnel with PHI access
- Business Associate Agreements (BAAs) executed with all hospital partners and relevant vendors (AWS, Azure)
- Access control policy: minimum necessary standard — employees access only the PHI required for their job function
- Workforce sanctions policy for HIPAA violations documented and distributed

### 3.2 Physical Safeguards
- All servers hosting PHI located in AWS GovCloud (US-East) — FedRAMP authorized
- No PHI stored on local developer machines — all access via VPN + virtual desktop environment
- Kiosk hardware at hospital sites managed by hospital IT under their existing physical security controls

### 3.3 Technical Safeguards
- **Encryption at rest:** AES-256 for all PHI in AWS HealthLake and S3
- **Encryption in transit:** TLS 1.3 for all API communications; certificate pinning on mobile app
- **Access controls:** Role-based access control (RBAC) with least-privilege principle; MFA required for all admin access
- **Automatic logoff:** Clinical dashboard sessions automatically terminate after 15 minutes of inactivity
- **Audit controls:** All PHI access events logged with user ID, timestamp, data accessed, action performed

---

## 4. Data Lifecycle

### 4.1 Intake (Patient → System)
1. Patient submits symptoms via kiosk/mobile — TLS 1.3 encrypted in transit
2. Data lands in AWS HealthLake ingestion layer — encrypted at rest immediately
3. PHI tokenization: patient identity replaced with rotating session token before data enters ML processing pipeline
4. Raw PHI retained in HealthLake (access: Clinical Staff + Compliance only)

### 4.2 Processing (Classification)
1. ML model receives de-identified feature vector (no direct PHI identifiers)
2. Classification result linked back to session token, not raw PHI
3. Result displayed to nurse on clinical dashboard via TLS 1.3 connection
4. Full intake + classification record written to EHR via FHIR R4 within 60 seconds

### 4.3 Training Data Pipeline
1. Historical hospital data received under BAA — stored in raw Bronze layer (access restricted)
2. Automated de-identification pipeline (HIPAA Safe Harbor: 18 identifiers removed + expert determination review)
3. De-identified data moves to Silver layer for feature engineering
4. Training data (Gold layer) contains no PHI — accessible to ML Engineers
5. De-identification audit log maintained and available for compliance review

### 4.4 Retention & Deletion
| Data Type | Retention Period | Deletion Method |
|-----------|-----------------|-----------------|
| Patient intake records (PHI) | 7 years | Cryptographic erasure (key destruction) |
| Audit trail logs | 7 years | Immutable — no deletion permitted |
| De-identified training data | Indefinite (non-PHI) | Standard deletion upon vendor contract end |
| System performance logs (non-PHI) | 2 years | Standard deletion |

---

## 5. Consent Framework

### Patient Consent Requirements
- Patients must be presented with a plain-language notice (available in all 15 supported languages) explaining:
  - What data is collected during intake
  - How it is used (triage classification, EHR integration)
  - Who can access it (care team, compliance)
  - Retention period
- Consent is recorded with timestamp, patient ID, and version of consent notice
- Patients retain the right to request their intake record under applicable state law

### Research Consent (Clinical Validation)
- Retrospective validation uses de-identified data — no additional consent required
- Prospective shadow-mode validation classified as QI — site-specific IRB exemption process followed
- Any future research use of patient data requires separate IRB approval and patient consent

---

## 6. Vendor Data Agreements

| Vendor | Service | PHI Access | Agreement Type |
|--------|---------|-----------|----------------|
| Amazon Web Services | HealthLake, S3, SageMaker | Yes | BAA + AWS HIPAA eligible services |
| Microsoft Azure | Azure OpenAI Service | No (de-identified only) | Standard DPA |
| Epic Systems | EHR integration | Yes | BAA + Epic App Orchard agreement |
| Cerner (Oracle Health) | EHR integration | Yes | BAA + Oracle Health agreement |

---

## 7. Breach Response Plan

### Detection & Assessment (0–24 hours)
1. **Detection:** Security monitoring alerts (AWS GuardDuty, CloudTrail anomalies) or employee report
2. **Containment DRI:** DevSecOps Engineer — activate within 60 minutes of detection
3. **Scope assessment:** How many patient records affected? What PHI was exposed? Is it ongoing?
4. **Escalation:** DevSecOps → Compliance Counsel → CTO → CMO within 2 hours

### Investigation (24–72 hours)
1. Forensic analysis of access logs to determine scope and attack vector
2. Legal review to determine HIPAA Breach Notification Rule applicability
3. Law enforcement notification if criminal activity suspected

### Notification (per HIPAA Breach Notification Rule)
| Recipient | Deadline | Method |
|-----------|----------|--------|
| Affected individuals | 60 days after discovery | First-class mail (or email if individual preference noted) |
| HHS (if ≥500 individuals) | 60 days after discovery | HHS online breach portal |
| Prominent media (if ≥500 in a state) | 60 days after discovery | Press release |
| HHS (if <500 individuals) | Annual log submission | HHS online portal |

---

## 8. SOC 2 Type II Roadmap

| Milestone | Target Date |
|-----------|-------------|
| Engage SOC 2 auditor | Month 11 |
| Readiness assessment complete | Month 11, Week 3 |
| 12-month observation period begins | Month 12 |
| SOC 2 Type II audit fieldwork | Month 23 |
| SOC 2 Type II report issued | Month 24 |

*Note: SOC 2 Type II requires a minimum 6-month observation period. Planning begins at Month 12 to ensure certification within Year 2 of operations.*
