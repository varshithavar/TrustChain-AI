
TOTAL_REQUIRED_FIELDS = 6


def calculate_confidence(
    default_probability,
    missing_fields=None,
    conflicting_evidence=None,
    source_reliability=1.0
):
    missing_fields = missing_fields or []
    conflicting_evidence = conflicting_evidence or {}

    model_certainty = max(
        default_probability,
        1 - default_probability
    )

    missing_count = min(
        len(missing_fields),
        TOTAL_REQUIRED_FIELDS
    )

    completeness_score = 1 - (
        0.20 * missing_count / TOTAL_REQUIRED_FIELDS
    )

    conflict_count = len(conflicting_evidence)

    conflict_score = max(
        0.50,
        1 - (0.15 * conflict_count)
    )

    source_reliability = max(
        0,
        min(1, source_reliability)
    )

    final_confidence = (
        model_certainty
        * completeness_score
        * conflict_score
        * source_reliability
    )

    if missing_fields or conflicting_evidence:
        recommendation = "MANUAL_REVIEW"
    else:
        recommendation = "CONTINUE_WITH_MODEL_DECISION"

    return {
        "model_certainty": round(model_certainty, 4),
        "completeness_score": round(completeness_score, 4),
        "conflict_score": round(conflict_score, 4),
        "source_reliability": round(source_reliability, 4),
        "evidence_adjusted_confidence": round(final_confidence, 4),
        "recommendation": recommendation
    }


if __name__ == "__main__":

    result = calculate_confidence(
        default_probability=0.0976,
        missing_fields=[],
        conflicting_evidence={
            "income": ["1100000", "1200000"]
        },
        source_reliability=1.0
    )

    print("\n===== TRUSTCHAIN AI: CONFIDENCE ANALYSIS =====")

    for key, value in result.items():
        print(f"{key}: {value}")
