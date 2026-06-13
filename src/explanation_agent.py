def generate_explanation(result, ml_score):

    explanations = []

    if len(result["violations"]) == 0:

        explanations.append(
            "No policy violations detected."
        )

    else:

        for violation in result["violations"]:

            explanations.append(
                f"{violation['rule']} : {violation['message']}"
            )

    explanations.append(
        f"ML fraud probability is {ml_score}%."
    )

    explanations.append(
        f"Final verdict classified as {result['verdict']}."
    )

    return "\n".join(explanations)