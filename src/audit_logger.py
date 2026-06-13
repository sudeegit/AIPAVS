import csv
import os
from datetime import datetime


def log_decision(
    claim_id,
    score,
    ml_score,
    verdict
):

    file_exists = os.path.exists(
        "data/audit_log.csv"
    )

    with open(
        "data/audit_log.csv",
        "a",
        newline=""
    ) as f:

        writer = csv.writer(f)

        if not file_exists:

            writer.writerow([
                "timestamp",
                "claim_id",
                "policy_score",
                "ml_score",
                "verdict"
            ])

        writer.writerow([
            datetime.now(),
            claim_id,
            score,
            ml_score,
            verdict
        ])