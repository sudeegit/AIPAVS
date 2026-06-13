import json
from document_agent import extract_claim
from fraud_agent import predict_fraud
from explanation_agent import generate_explanation
from notification_agent import generate_notifications
from audit_logger import log_decision
# ------------------------------------
# BENCHMARK DATA
# ------------------------------------

MAX_ADMISSION_DAYS = {
    "Appendicitis": 7,
    "Hip Replacement": 15
}

BENCHMARK_AMOUNTS = {
    "Appendectomy": 60000,
    "Hip Surgery": 200000
}


# ------------------------------------
# RULE ENGINE
# ------------------------------------

def evaluate_claim(claim):

    score = 0

    violations = []

    # R-014.2.1
    max_days = MAX_ADMISSION_DAYS.get(
        claim["diagnosis"],
        10
    )

    if claim["admission_days"] > max_days:

        score += 15

        violations.append({
            "rule": "R-014.2.1",
            "message":
            f"Admission duration exceeds limit ({max_days} days)"
        })

    # R-038.2.4

    benchmark = BENCHMARK_AMOUNTS.get(
        claim["procedure"],
        100000
    )

    if claim["claim_amount"] > benchmark * 1.2:

        score += 20

        violations.append({
            "rule": "R-038.2.4",
            "message":
            "Claim amount exceeds PMJAY benchmark"
        })

    # R-047.1.1

    if claim["documents_present"] < 4:

        score += 10

        violations.append({
            "rule": "R-047.1.1",
            "message":
            "Missing mandatory documents"
        })

    # R-056.3.2

    if claim["duplicate_claim"]:

        score += 25

        violations.append({
            "rule": "R-056.3.2",
            "message":
            "Duplicate claim detected"
        })

    # R-063.4.1

    if (
        claim["diagnosis"] == "Hip Replacement"
        and claim["age"] < 30
    ):

        score += 15

        violations.append({
            "rule": "R-063.4.1",
            "message":
            "Age profile inconsistent with diagnosis"
        })

    # FINAL VERDICT

    if score <= 25:

        verdict = "GENUINE"

    elif score <= 55:

        verdict = "AMBIGUOUS"

    else:

        verdict = "FRAUD"

    return {
        "claim_id": claim["claim_id"],
        "score": score,
        "verdict": verdict,
        "violations": violations
    }


# ------------------------------------
# DOCUMENT PIPELINE
# ------------------------------------

with open(
    "data/sample_documents.txt",
    "r",
    encoding="utf-8"
) as f:

    raw_text = f.read()

claims_text = raw_text.split(
    "Claim ID:"
)

for section in claims_text:

    if not section.strip():
        continue

    section = "Claim ID:" + section

    claim = extract_claim(
        section
    )

    result = evaluate_claim(
        claim
    )
    ml_score = predict_fraud(
        claim
    )
    explanation = generate_explanation(
    result,
    ml_score
    )
    notifications = generate_notifications(
        result
    )
    log_decision(
        result["claim_id"],
        result["score"],
        ml_score,
        result["verdict"]
    )
    print("\n" + "="*50)

    print(
        f"Claim: {result['claim_id']}"
    )

    print(
        f"Score: {result['score']}"
    )

    print(
        f"Verdict: {result['verdict']}"
    )
    print(
    f"ML Fraud Probability: {ml_score}%"
    )
    print("\nExplanation:")

    print(
        explanation
    )
    print(
        "\nViolations:"
    )

    for v in result["violations"]:

        print(
            f"{v['rule']} -> {v['message']}"
        )
    print("\nNotifications:")

    print(
        f"Hospital: {notifications['hospital']}"
    )

    print(
        f"Doctor: {notifications['doctor']}"
    )

    print(
        f"Patient: {notifications['patient']}"
    )