
from src.engine.confidence_score import calculate_confidence


def test_confidence_score_returns_valid_result():
    result = calculate_confidence(
        default_probability=0.10,
        missing_fields=[],
        conflicting_evidence={},
        source_reliability=1.0
    )

    assert 0 <= result["evidence_adjusted_confidence"] <= 1
    assert result["model_certainty"] == 0.9
    assert result["recommendation"] == "CONTINUE_WITH_MODEL_DECISION"


def test_conflicting_evidence_requires_manual_review():
    result = calculate_confidence(
        default_probability=0.10,
        missing_fields=[],
        conflicting_evidence={
            "income": ["1100000", "1200000"]
        },
        source_reliability=1.0
    )

    assert result["recommendation"] == "MANUAL_REVIEW"


def test_missing_fields_reduce_completeness():
    result = calculate_confidence(
        default_probability=0.10,
        missing_fields=["income"],
        conflicting_evidence={},
        source_reliability=1.0
    )

    assert result["completeness_score"] < 1.0
    assert result["recommendation"] == "MANUAL_REVIEW"
