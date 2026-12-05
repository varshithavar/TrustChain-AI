
import joblib

model = joblib.load("models/loan_model.pkl")

FEATURES = [
    "income",
    "loan_amount",
    "credit_score",
    "employment_years",
    "existing_debt",
    "previous_defaults"
]


def make_decision(application):

    # Check missing fields
    missing = [
        field for field in FEATURES
        if field not in application or application[field] is None
    ]

    if missing:
        return {
            "decision": "MANUAL_REVIEW",
            "reason": f"Missing fields: {missing}",
            "confidence": 0.0
        }

    # Check invalid values
    if (
        application["income"] <= 0
        or application["loan_amount"] <= 0
        or not 300 <= application["credit_score"] <= 850
        or application["employment_years"] < 0
        or application["existing_debt"] < 0
        or application["previous_defaults"] < 0
    ):
        return {
            "decision": "MANUAL_REVIEW",
            "reason": "Invalid application information",
            "confidence": 0.0
        }

    # Prepare model input
    X = [[application[field] for field in FEATURES]]

    # Predict default probability
    probability = float(model.predict_proba(X)[0][1])

    # Apply policy rules
    if application["credit_score"] < 450:
        decision = "MANUAL_REVIEW"
        reason = "Credit score requires verification"

    elif application["previous_defaults"] >= 2:
        decision = "MANUAL_REVIEW"
        reason = "Multiple previous defaults"

    elif probability >= 0.65:
        decision = "REJECT"
        reason = "Predicted risk exceeds threshold"

    elif probability <= 0.35:
        decision = "APPROVE"
        reason = "Predicted risk is within low-risk threshold"

    else:
        decision = "MANUAL_REVIEW"
        reason = "Intermediate risk requires review"

    confidence = max(probability, 1 - probability)

    return {
        "decision": decision,
        "default_probability": round(probability, 4),
        "confidence": round(confidence, 4),
        "reason": reason
    }


if __name__ == "__main__":

    sample_application = {
        "income": 1200000,
        "loan_amount": 300000,
        "credit_score": 750,
        "employment_years": 5,
        "existing_debt": 50000,
        "previous_defaults": 0
    }

    result = make_decision(sample_application)

    print("\n===== TRUSTCHAIN AI =====")

    for key, value in result.items():
        print(f"{key}: {value}")
