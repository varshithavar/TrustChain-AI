
def attribute_error(
    predicted_outcome,
    actual_outcome,
    missing_fields=None,
    conflicting_evidence=None,
    policy_override=False
):
    missing_fields = missing_fields or []
    conflicting_evidence = conflicting_evidence or {}

    predicted_outcome = predicted_outcome.lower()
    actual_outcome = actual_outcome.lower()

    print("\n===== TRUSTCHAIN AI: ERROR ATTRIBUTION =====")

    # Check whether prediction was correct
    if predicted_outcome == actual_outcome:
        print("Prediction status: CORRECT")
        print("No prediction error detected.")
        return {
            "status": "CORRECT",
            "possible_causes": []
        }

    print("Prediction status: INCORRECT")

    possible_causes = []

    # Data quality investigation
    if missing_fields or conflicting_evidence:
        possible_causes.append("DATA_QUALITY")

    # Policy investigation
    if policy_override:
        possible_causes.append("POLICY_RULE")

    # Model investigation
    possible_causes.append("MODEL_PREDICTION")

    print("\nPossible error contributors:")

    for cause in possible_causes:
        print("-", cause)

    print("\nMissing fields:", missing_fields)
    print("Conflicting evidence:", conflicting_evidence)
    print("Policy override:", policy_override)

    print(
        "\nNote: These are possible contributors, "
        "not proven causes."
    )

    return {
        "status": "INCORRECT",
        "possible_causes": possible_causes
    }


if __name__ == "__main__":

    # Demonstration: model predicted default,
    # but the actual outcome was repayment.

    result = attribute_error(
        predicted_outcome="defaulted",
        actual_outcome="repaid",
        missing_fields=[],
        conflicting_evidence={
            "income": ["1100000", "1200000"]
        },
        policy_override=False
    )

    print("\nAttribution result:", result)
