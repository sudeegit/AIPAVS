def generate_notifications(result):

    verdict = result["verdict"]

    messages = {}

    if verdict == "FRAUD":

        messages["hospital"] = (
            "Claim suspended pending fraud review."
        )

        messages["doctor"] = (
            "No action. Case escalated to fraud team."
        )

        messages["patient"] = (
            "Your claim is under review."
        )

    elif verdict == "AMBIGUOUS":

        messages["hospital"] = (
            "Additional documentation required."
        )

        messages["doctor"] = (
            "Please provide clarification."
        )

        messages["patient"] = (
            "Claim is currently under review."
        )

    else:

        messages["hospital"] = (
            "Cashless authorization approved."
        )

        messages["doctor"] = (
            "No further action required."
        )

        messages["patient"] = (
            "Your claim has been approved."
        )

    return messages