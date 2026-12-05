
from src.engine.decision_engine import make_decision


def test_decision_engine_returns_valid_decision():
    applicant = {
        "income": 1200000,
        "loan_amount": 300000,
        "credit_score": 750,
        "employment_years": 5,
        "existing_debt": 50000,
        "previous_defaults": 0
    }

    result = make_decision(applicant)

    assert result["decision"] in [
        "APPROVE",
        "REJECT",
        "MANUAL_REVIEW"
    ]
    assert 0 <= result["default_probability"] <= 1
    assert 0 <= result["confidence"] <= 1


def test_low_credit_score_requires_manual_review():
    applicant = {
        "income": 500000,
        "loan_amount": 200000,
        "credit_score": 400,
        "employment_years": 2,
        "existing_debt": 50000,
        "previous_defaults": 0
    }

    result = make_decision(applicant)

    assert result["decision"] == "MANUAL_REVIEW"
