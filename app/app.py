import streamlit as st
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "src"
        )
    )
)

from document_agent import extract_claim
from policy_engine import evaluate_claim
from fraud_agent import predict_fraud
st.set_page_config(
    page_title="AI-PAVS",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 AI-PAVS")
st.subheader(
    "AI-Powered Prior Authorization Validation System"
)

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Cases Today",
        "248"
    )

with col2:
    st.metric(
        "Auto Approved",
        "174"
    )

with col3:
    st.metric(
        "Flagged",
        "41"
    )

with col4:
    st.metric(
        "Fraud Detected",
        "33"
    )

st.markdown("---")

claim_text = st.text_area(
    "Paste Claim Document",
    height=250
)

if st.button("Analyze Claim"):

    try:

        claim = extract_claim(
            claim_text
        )

        result = evaluate_claim(
            claim
        )

        ml_score = predict_fraud(
            claim
        )

        st.success(
            "Analysis Completed"
        )

        st.markdown(
            "## Results"
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                "Policy Score",
                result["score"]
            )

        with c2:
            st.metric(
                "ML Fraud Probability",
                f"{ml_score}%"
            )

        with c3:
            st.metric(
                "Verdict",
                result["verdict"]
            )

        st.markdown(
            "### Violations"
        )

        if len(
            result["violations"]
        ) == 0:

            st.success(
                "No violations detected"
            )

        for v in result["violations"]:

            st.error(
                f"{v['rule']} - {v['message']}"
            )

    except Exception as e:

        st.error(
            f"Error: {str(e)}"
        )