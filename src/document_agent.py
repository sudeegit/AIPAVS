import re

def extract_claim(text):

    claim = {}

    claim["claim_id"] = re.search(
        r"Claim ID:\s*(.*)",
        text
    ).group(1).strip()

    claim["age"] = int(
        re.search(
            r"Patient Age:\s*(\d+)",
            text
        ).group(1)
    )

    claim["diagnosis"] = re.search(
        r"Diagnosis:\s*(.*)",
        text
    ).group(1).strip()

    claim["procedure"] = re.search(
        r"Procedure:\s*(.*)",
        text
    ).group(1).strip()

    claim["claim_amount"] = int(
        re.search(
            r"Claim Amount:\s*(\d+)",
            text
        ).group(1)
    )

    claim["admission_days"] = int(
        re.search(
            r"Admission Days:\s*(\d+)",
            text
        ).group(1)
    )

    claim["documents_present"] = int(
        re.search(
            r"Documents Present:\s*(\d+)",
            text
        ).group(1)
    )

    duplicate = re.search(
        r"Duplicate Claim:\s*(.*)",
        text
    ).group(1).strip()

    claim["duplicate_claim"] = (
        duplicate.lower() == "yes"
    )

    return claim