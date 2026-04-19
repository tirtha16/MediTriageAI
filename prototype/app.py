"""
MediTriageAI — Streamlit Web App
Provides a browser-based patient intake and triage UI
powered by the Claude-backed symptom classifier.
"""

import streamlit as st
from symptom_classifier import classify_symptoms, ROUTING_LABELS, LEVEL_EMOJI

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="MediTriageAI",
    page_icon="🏥",
    layout="centered",
)

# ---------------------------------------------------------------------------
# Styling
# ---------------------------------------------------------------------------
LEVEL_COLORS = {
    1: "#FF4B4B",   # Red
    2: "#FF8C00",   # Orange
    3: "#FFD700",   # Yellow
    4: "#00C853",   # Green
    5: "#2979FF",   # Blue
}

st.markdown("""
    <style>
    .title { font-size: 2rem; font-weight: 700; color: #1a1a2e; }
    .subtitle { font-size: 1rem; color: #555; margin-bottom: 1.5rem; }
    .result-box { padding: 1.2rem 1.5rem; border-radius: 10px;
                  margin-top: 1rem; color: white; }
    .factor-item { background: #f0f4ff; padding: 0.4rem 0.8rem;
                   border-radius: 6px; margin: 0.2rem 0;
                   font-size: 0.9rem; color: #333; }
    .sentinel-box { background: #fff3cd; border-left: 4px solid #ffc107;
                    padding: 0.8rem 1rem; border-radius: 6px;
                    color: #7d5a00; margin-top: 0.8rem; }
    </style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.markdown('<div class="title">🏥 MediTriageAI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">AI-powered patient triage — '
    'Enter symptoms to receive an urgency classification and care routing.</div>',
    unsafe_allow_html=True,
)
st.divider()

# ---------------------------------------------------------------------------
# Input form
# ---------------------------------------------------------------------------
with st.form("triage_form"):
    col1, col2 = st.columns([3, 1])
    with col1:
        chief_complaint = st.text_area(
            "Chief Complaint *",
            placeholder="Describe your main symptom (e.g. chest pain radiating to left arm)",
            height=100,
        )
    with col2:
        age = st.number_input("Age *", min_value=0, max_value=120, value=35, step=1)

    additional_info = st.text_area(
        "Additional Information (optional)",
        placeholder="Duration, severity (1-10), relevant medical history, medications...",
        height=80,
    )

    submitted = st.form_submit_button("🔍 Analyse Symptoms", use_container_width=True)

# ---------------------------------------------------------------------------
# Demo case buttons (sidebar)
# ---------------------------------------------------------------------------
st.sidebar.header("Demo Cases")
st.sidebar.caption("Click any case to pre-fill the form.")

DEMO_CASES = {
    "🔴 Chest Pain (STEMI)": {
        "complaint": "Chest pain radiating to left arm, heavy sweating",
        "age": 58,
        "info": "Onset 20 minutes ago, pain 9/10, hypertension history",
    },
    "🟠 Meningitis Concern": {
        "complaint": "Severe headache, high fever, neck stiffness",
        "age": 23,
        "info": "Developed over 6 hours, light sensitivity, confused",
    },
    "🟡 Abdominal Pain": {
        "complaint": "Severe right lower abdominal pain, nausea, vomiting",
        "age": 27,
        "info": "Worsening over 8 hours, rebound tenderness on exam",
    },
    "🟢 Sprained Ankle": {
        "complaint": "Twisted ankle playing football",
        "age": 19,
        "info": "Can bear weight, mild swelling, no numbness",
    },
    "🔵 Common Cold": {
        "complaint": "Runny nose, mild sore throat, low-grade fever",
        "age": 31,
        "info": "Symptoms 2 days, no underlying conditions",
    },
}

for label, data in DEMO_CASES.items():
    if st.sidebar.button(label, use_container_width=True):
        st.session_state["demo_complaint"] = data["complaint"]
        st.session_state["demo_age"] = data["age"]
        st.session_state["demo_info"] = data["info"]
        st.rerun()

# Pre-fill from demo selection
if "demo_complaint" in st.session_state:
    chief_complaint = st.session_state.pop("demo_complaint")
    age = st.session_state.pop("demo_age")
    additional_info = st.session_state.pop("demo_info")

# ---------------------------------------------------------------------------
# Results
# ---------------------------------------------------------------------------
if submitted:
    if not chief_complaint.strip():
        st.error("Please enter a chief complaint.")
    else:
        with st.spinner("Analysing symptoms with MediTriageAI..."):
            try:
                result = classify_symptoms(chief_complaint, age, additional_info)
            except Exception as e:
                st.error(f"Classification error: {e}")
                st.stop()

        level = result["urgency_level"]
        color = LEVEL_COLORS.get(level, "#888")
        emoji = LEVEL_EMOJI.get(level, "⚪")

        # --- Urgency banner ---
        st.markdown(
            f'<div class="result-box" style="background:{color};">'
            f'<h2 style="margin:0">{emoji} Level {level} — {result["urgency_label"]}</h2>'
            f'<p style="margin:0.3rem 0 0">Confidence: <b>{result["confidence"]}</b></p>'
            f'</div>',
            unsafe_allow_html=True,
        )

        # --- Routing ---
        routing_text = ROUTING_LABELS.get(result["routing"], result["routing"])
        st.info(f"**Recommended Pathway:** {routing_text}")

        # --- Contributing factors ---
        st.subheader("Contributing Factors")
        for factor in result["contributing_factors"]:
            st.markdown(
                f'<div class="factor-item">• {factor}</div>',
                unsafe_allow_html=True,
            )

        # --- Clinical reasoning ---
        st.subheader("Clinical Reasoning")
        st.write(result["reasoning"])

        # --- Sentinel flag ---
        if result.get("sentinel_flag"):
            st.markdown(
                '<div class="sentinel-box">'
                '<b>⚠️ Sentinel Flag Activated</b><br>'
                'High-acuity symptom combination detected. '
                'Nurse acknowledgement is required before routing executes.'
                '</div>',
                unsafe_allow_html=True,
            )

        # --- Raw JSON expander ---
        with st.expander("View raw API response"):
            st.json(result)

        st.divider()
        st.caption(
            "⚕️ MediTriageAI is a decision-support tool. "
            "All triage decisions must be reviewed and confirmed by a licensed clinical professional."
        )
