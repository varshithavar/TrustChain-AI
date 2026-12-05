
import networkx as nx

REQUIRED_FIELDS = [
    "income",
    "loan_amount",
    "credit_score",
    "employment_years",
    "existing_debt",
    "previous_defaults"
]


def analyze_evidence(application, evidence_records):
    """Check for missing fields and conflicting evidence."""

    missing_fields = [
        field for field in REQUIRED_FIELDS
        if field not in application or application[field] is None
    ]

    values_by_field = {}

    for record in evidence_records:
        field = record["field"]
        value = record["value"]

        values_by_field.setdefault(field, set()).add(str(value))

    conflicts = {
        field: list(values)
        for field, values in values_by_field.items()
        if len(values) > 1
    }

    return {
        "missing_fields": missing_fields,
        "conflicts": conflicts
    }


def build_evidence_graph(application, evidence_records, decision):
    """Build a traceable graph of applicant, evidence, sources and decision."""

    graph = nx.DiGraph()

    graph.add_node("Applicant", node_type="applicant")
    graph.add_node("Decision", node_type="decision",
                   decision=decision)

    for index, record in enumerate(evidence_records):
        field = record["field"]
        value = record["value"]
        source = record["source"]

        evidence_id = f"Evidence_{index}"

        graph.add_node(
            evidence_id,
            node_type="evidence",
            field=field,
            value=value
        )

        graph.add_node(
            source,
            node_type="source"
        )

        graph.add_edge(
            "Applicant",
            evidence_id,
            relation="HAS_EVIDENCE"
        )

        graph.add_edge(
            evidence_id,
            source,
            relation="PROVIDED_BY"
        )

        graph.add_edge(
            evidence_id,
            "Decision",
            relation="CONSIDERED_IN_DECISION"
        )

    return graph


if __name__ == "__main__":

    sample_application = {
        "income": 1200000,
        "loan_amount": 300000,
        "credit_score": 750,
        "employment_years": 5,
        "existing_debt": 50000,
        "previous_defaults": 0
    }

    # Demonstration evidence from different sources.
    # These are sample records, not verified real documents.
    sample_evidence = [
        {"field": "income", "value": 1200000,
         "source": "Salary Slip"},
        {"field": "income", "value": 1100000,
         "source": "Bank Statement"},
        {"field": "loan_amount", "value": 300000,
         "source": "Loan Application"},
        {"field": "credit_score", "value": 750,
         "source": "Credit Report"},
        {"field": "employment_years", "value": 5,
         "source": "Employment Record"},
        {"field": "existing_debt", "value": 50000,
         "source": "Bank Statement"},
        {"field": "previous_defaults", "value": 0,
         "source": "Credit Report"}
    ]

    analysis = analyze_evidence(
        sample_application,
        sample_evidence
    )

    graph = build_evidence_graph(
        sample_application,
        sample_evidence,
        "APPROVE"
    )

    print("\n===== TRUSTCHAIN AI: EVIDENCE ANALYSIS =====")

    print("\nMissing fields:")
    print(analysis["missing_fields"] or "None")

    print("\nConflicting evidence:")
    print(analysis["conflicts"] or "None")

    print("\nEvidence graph:")
    print("Total nodes:", graph.number_of_nodes())
    print("Total connections:", graph.number_of_edges())

    print("\nGraph connections:")
    for source, target, details in graph.edges(data=True):
        print(
            f"{source} -> {target} "
            f"[{details['relation']}]"
        )

    print("\nEvidence graph created successfully!")
