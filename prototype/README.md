# MediTriageAI — Working Prototype

A functional Python prototype that classifies patient symptoms into ESI urgency levels
using the Claude API and routes patients to the appropriate care pathway.

---

## Files

| File | What it does |
|------|-------------|
| `symptom_classifier.py` | Core classifier — calls Claude API, returns structured triage JSON |
| `app.py` | Streamlit web UI — browser-based intake form with live results |
| `prompts.py` | All LLM system prompts, centralised for easy iteration |
| `requirements.txt` | Python dependencies |

---

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set your Anthropic API key
export ANTHROPIC_API_KEY="your_key_here"
```

Get a free API key at [console.anthropic.com](https://console.anthropic.com)

---

## Run — CLI Demo (5 clinical cases)

```bash
python symptom_classifier.py
# → choose "demo" at the prompt
```

**Sample output:**
```
Case 1: Potential STEMI (sentinel)
Patient (Age 58): Chest pain radiating to left arm, sweating heavily

====================================================
  MEDITRIAGE AI — TRIAGE ASSESSMENT
====================================================
  🔴  LEVEL 1 — CRITICAL
  Confidence : HIGH
  Routing    : Emergency Department — IMMEDIATE

  CONTRIBUTING FACTORS:
    1. Chest pain with radiation to left arm — classic ischaemic pattern
    2. Diaphoresis (heavy sweating) — autonomic response indicating cardiac stress
    3. Age 58 with hypertension history — elevated cardiovascular risk

  ⚠️  SENTINEL FLAG ACTIVATED
  Nurse acknowledgement required before routing executes.
====================================================
```

---

## Run — Streamlit Web App

```bash
streamlit run app.py
```

Opens at `http://localhost:8501` — includes:
- Patient intake form (complaint + age + additional info)
- 5 pre-built demo cases in the sidebar
- Colour-coded urgency banner
- Contributing factors and clinical reasoning
- Raw API response viewer

---

## How the Prompt Works

The system prompt in `prompts.py` defines:
- ESI 5-level urgency scale with clear clinical criteria
- 6 sentinel symptom combinations (always Level 1–2)
- Age modifiers (elderly/infant patients get +1 urgency level)
- Strict JSON output format for reliable parsing

This is a live demonstration of **prompt engineering** for a safety-critical classification task.

---

## Tech Stack

- **LLM:** Claude claude-sonnet-4-6 (Anthropic)
- **UI:** Streamlit
- **Language:** Python 3.10+
