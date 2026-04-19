"""
MediTriageAI — Symptom Classifier
Uses Claude API to classify patient symptoms into ESI urgency levels
and route patients to the appropriate care pathway.
"""

import json
import os
import anthropic
from prompts import TRIAGE_SYSTEM_PROMPT

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


ROUTING_LABELS = {
    "ED_IMMEDIATE": "Emergency Department — IMMEDIATE",
    "ED_STANDARD":  "Emergency Department — Standard",
    "URGENT_CARE":  "Urgent Care Center",
    "TELEHEALTH":   "Telehealth Consultation",
    "SELF_CARE":    "Self-Care / Primary Care Follow-up",
}

LEVEL_EMOJI = {1: "🔴", 2: "🟠", 3: "🟡", 4: "🟢", 5: "🔵"}


def classify_symptoms(chief_complaint: str, age: int, additional_info: str = "") -> dict:
    """
    Send patient symptoms to Claude and return structured triage assessment.

    Returns a dict with keys:
        urgency_level, urgency_label, confidence, contributing_factors,
        routing, reasoning, sentinel_flag
    """
    user_message = f"""Patient Information:
Age: {age}
Chief Complaint: {chief_complaint}
Additional Information: {additional_info or "None provided"}

Assess urgency level and provide triage classification in JSON."""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=TRIAGE_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_message}],
    )

    return json.loads(response.content[0].text)


def format_result(result: dict) -> str:
    """Format a triage result dict into a readable CLI output block."""
    emoji = LEVEL_EMOJI.get(result["urgency_level"], "⚪")
    routing = ROUTING_LABELS.get(result["routing"], result["routing"])

    lines = [
        "",
        "=" * 52,
        "  MEDITRIAGE AI — TRIAGE ASSESSMENT",
        "=" * 52,
        f"  {emoji}  LEVEL {result['urgency_level']} — {result['urgency_label']}",
        f"  Confidence : {result['confidence']}",
        f"  Routing    : {routing}",
        "",
        "  CONTRIBUTING FACTORS:",
    ]
    for i, factor in enumerate(result["contributing_factors"], 1):
        lines.append(f"    {i}. {factor}")

    lines += [
        "",
        "  CLINICAL REASONING:",
        f"    {result['reasoning']}",
    ]

    if result.get("sentinel_flag"):
        lines += [
            "",
            "  ⚠️  SENTINEL FLAG ACTIVATED",
            "  High-acuity symptom combination detected.",
            "  Nurse acknowledgement required before routing.",
        ]

    lines.append("=" * 52)
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Demo cases — mirrors the clinical scenarios described in the PRD
# ---------------------------------------------------------------------------
DEMO_CASES = [
    {
        "label": "Potential STEMI (sentinel)",
        "chief_complaint": "Chest pain radiating to left arm, sweating heavily",
        "age": 58,
        "additional_info": "Onset 20 minutes ago, pain 9/10, history of hypertension",
    },
    {
        "label": "Meningitis concern (sentinel)",
        "chief_complaint": "Severe headache, high fever, neck stiffness, confused",
        "age": 23,
        "additional_info": "Symptoms developed over 6 hours, sensitivity to light",
    },
    {
        "label": "Minor sprain",
        "chief_complaint": "Twisted ankle playing football",
        "age": 19,
        "additional_info": "Can bear weight, mild swelling, no numbness",
    },
    {
        "label": "Common cold",
        "chief_complaint": "Runny nose, mild sore throat, low-grade fever",
        "age": 31,
        "additional_info": "Symptoms for 2 days, vaccinated, no underlying conditions",
    },
    {
        "label": "Appendicitis concern",
        "chief_complaint": "Severe right lower abdominal pain, nausea, vomiting",
        "age": 27,
        "additional_info": "Pain worsening over 8 hours, rebound tenderness",
    },
]


def run_demo():
    print("\nMediTriageAI — Running 5 Clinical Demo Cases")
    print("=" * 52)
    for i, case in enumerate(DEMO_CASES, 1):
        print(f"\nCase {i}: {case['label']}")
        print(f"Patient (Age {case['age']}): {case['chief_complaint']}")
        result = classify_symptoms(
            chief_complaint=case["chief_complaint"],
            age=case["age"],
            additional_info=case["additional_info"],
        )
        print(format_result(result))


def run_interactive():
    print("\nMediTriageAI — Interactive Triage")
    print("Enter patient details below.\n")
    age = int(input("Patient age: "))
    complaint = input("Chief complaint: ").strip()
    additional = input("Additional information (Enter to skip): ").strip()
    print("\nAnalysing symptoms...")
    result = classify_symptoms(complaint, age, additional)
    print(format_result(result))


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("MediTriageAI — Symptom Triage Classifier")
    print("Powered by Claude (Anthropic)\n")
    mode = input("Run [demo] or [interactive]? ").strip().lower()

    if mode == "demo":
        run_demo()
    else:
        run_interactive()
