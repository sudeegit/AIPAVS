import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv(
    "data/fraud_training_data.csv"
)

X = df[
    [
        "age",
        "claim_amount",
        "admission_days",
        "documents_present",
        "duplicate_claim"
    ]
]

y = df["fraud"]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

joblib.dump(
    model,
    "models/fraud_model.pkl"
)

print("Fraud model saved successfully.")