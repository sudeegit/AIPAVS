import joblib

model = joblib.load(
    "models/fraud_model.pkl"
)

def predict_fraud(claim):

    probability = model.predict_proba(
        [[
            claim["age"],
            claim["claim_amount"],
            claim["admission_days"],
            claim["documents_present"],
            int(claim["duplicate_claim"])
        ]]
    )[0][1]

    return round(
        probability * 100,
        2
    )