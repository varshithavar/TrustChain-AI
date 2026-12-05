
import streamlit as st
import sqlite3
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

from src.engine.decision_engine import make_decision
from src.engine.confidence_score import calculate_confidence
from src.audit.audit_trail import save_decision, view_audit_records
from src.feedback.feedback_learning import record_feedback


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="TrustChain AI",
    page_icon="🔗",
    layout="wide"
)

DATABASE = "data/trustchain_audit.db"

# Demonstration evidence records
EVIDENCE_RECORDS = [
    ("Evidence_0", "Salary Slip", "Income", "1100000"),
    ("Evidence_1", "Bank Statement", "Income", "1200000"),
    ("Evidence_2", "Loan Application", "Loan Amount", "300000"),
    ("Evidence_3", "Credit Report", "Credit Score", "750"),
    ("Evidence_4", "Employment Record", "Employment Years", "5"),
    ("Evidence_5", "Bank Statement", "Existing Debt", "50000"),
    ("Evidence_6", "Credit Report", "Previous Defaults", "0")
]

CONFLICTS = {
    "income": ["1100000", "1200000"]
}


# =====================================================
# HEADER
# =====================================================

st.title("🔗 TrustChain AI")

st.subheader(
    "Explainable, Evidence-Driven AI Decision System"
)

st.write(
    "A transparent AI prototype combining machine learning, "
    "evidence quality, confidence scoring, audit trails and feedback."
)

st.divider()


# =====================================================
# NAVIGATION
# =====================================================

st.sidebar.title("TrustChain AI")

page = st.sidebar.radio(
    "Choose a module",
    [
        "Loan Decision",
        "Evidence Analysis",
        "Audit History",
        "Outcome Feedback",
        "Source Reliability",
        "About Project"
    ]
)


# =====================================================
# 1. LOAN DECISION
# =====================================================

if page == "Loan Decision":

    st.header("Loan Application")

    with st.form("loan_application"):

        applicant_id = st.text_input(
            "Applicant ID",
            value="DEMO-001"
        )

        col1, col2 = st.columns(2)

        with col1:

            income = st.number_input(
                "Annual Income",
                min_value=1,
                value=1200000
            )

            loan_amount = st.number_input(
                "Loan Amount",
                min_value=1,
                value=300000
            )

            credit_score = st.number_input(
                "Credit Score",
                min_value=300,
                max_value=850,
                value=750
            )

        with col2:

            employment_years = st.number_input(
                "Employment Years",
                min_value=0,
                value=5
            )

            existing_debt = st.number_input(
                "Existing Debt",
                min_value=0,
                value=50000
            )

            previous_defaults = st.number_input(
                "Previous Defaults",
                min_value=0,
                value=0
            )

        submitted = st.form_submit_button(
            "Analyze Application",
            type="primary"
        )

    if submitted:

        application = {
            "applicant_id": applicant_id,
            "income": income,
            "loan_amount": loan_amount,
            "credit_score": credit_score,
            "employment_years": employment_years,
            "existing_debt": existing_debt,
            "previous_defaults": previous_defaults
        }

        result = make_decision(application)

        st.session_state["application"] = application
        st.session_state["decision"] = result

        # Clear previous saved ID when a new analysis is performed
        st.session_state.pop("last_decision_id", None)

    if "decision" in st.session_state:

        application = st.session_state["application"]
        result = st.session_state["decision"]

        st.divider()
        st.subheader("Machine Learning Result")

        if "default_probability" not in result:

            st.warning(
                result.get("reason", "Application requires manual review.")
            )

        else:

            probability = result["default_probability"]

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "ML Decision",
                result["decision"]
            )

            col2.metric(
                "Default Probability",
                f"{probability * 100:.2f}%"
            )

            col3.metric(
                "Model Certainty",
                f"{result['confidence'] * 100:.2f}%"
            )

            st.info("Reason: " + result["reason"])

            st.divider()

            st.subheader("Evidence Quality")

            st.warning(
                "Income conflict detected: Salary Slip = ₹11,00,000; "
                "Bank Statement = ₹12,00,000"
            )

            confidence = calculate_confidence(
                default_probability=probability,
                missing_fields=[],
                conflicting_evidence=CONFLICTS,
                source_reliability=1.0
            )

            col1, col2 = st.columns(2)

            col1.metric(
                "Evidence-Adjusted Confidence",
                f"{confidence['evidence_adjusted_confidence'] * 100:.2f}%"
            )

            col2.metric(
                "Final Recommendation",
                confidence["recommendation"]
            )

            with st.expander("View confidence breakdown"):

                st.json(confidence)

            st.divider()

            if confidence["recommendation"] == "MANUAL_REVIEW":

                st.warning(
                    "MANUAL REVIEW: Conflicting evidence requires verification."
                )

            else:

                st.success(
                    "Continue with the machine learning recommendation."
                )

            if st.button("Save Decision to Audit Trail"):

                decision_id = save_decision(
                    application=application,
                    model_probability=probability,
                    original_decision=result["decision"],
                    final_recommendation=confidence["recommendation"],
                    confidence=confidence[
                        "evidence_adjusted_confidence"
                    ],
                    reason=result["reason"],
                    evidence_conflicts=CONFLICTS,
                    missing_fields=[]
                )

                st.session_state["last_decision_id"] = decision_id

                st.success(
                    f"Decision saved successfully! ID: {decision_id}"
                )

            if "last_decision_id" in st.session_state:

                st.info(
                    "Saved Decision ID: "
                    + st.session_state["last_decision_id"]
                )


# =====================================================
# 2. EVIDENCE ANALYSIS WITH NETWORKX GRAPH
# =====================================================

elif page == "Evidence Analysis":

    st.header("Evidence Analysis")

    st.write(
        "Visual representation of the relationships between "
        "the applicant, evidence, sources and decision."
    )

    # Create directed graph
    G = nx.DiGraph()

    G.add_node(
        "Applicant",
        node_type="applicant"
    )

    G.add_node(
        "Decision",
        node_type="decision"
    )

    # Add evidence and source nodes
    for evidence_id, source, field, value in EVIDENCE_RECORDS:

        G.add_node(
            evidence_id,
            node_type="evidence",
            label=f"{field}: {value}"
        )

        G.add_node(
            source,
            node_type="source"
        )

        G.add_edge(
            "Applicant",
            evidence_id,
            relationship="HAS_EVIDENCE"
        )

        G.add_edge(
            evidence_id,
            source,
            relationship="PROVIDED_BY"
        )

        G.add_edge(
            evidence_id,
            "Decision",
            relationship="CONSIDERED_IN_DECISION"
        )

    # Display graph
    st.subheader("Evidence Relationship Graph")

    fig, ax = plt.subplots(figsize=(16, 10))

    position = nx.spring_layout(
        G,
        seed=42,
        k=1.5
    )

    node_colors = []

    for node in G.nodes():

        node_type = G.nodes[node].get("node_type")

        if node_type == "applicant":
            node_colors.append("lightgreen")

        elif node_type == "decision":
            node_colors.append("orange")

        elif node_type == "source":
            node_colors.append("skyblue")

        else:
            node_colors.append("lightgrey")

    nx.draw_networkx(
        G,
        position,
        ax=ax,
        with_labels=True,
        node_color=node_colors,
        node_size=2400,
        font_size=8,
        font_weight="bold",
        arrows=True,
        arrowsize=18,
        edge_color="grey"
    )

    ax.set_title(
        "TrustChain AI Evidence Graph",
        fontsize=16
    )

    ax.axis("off")

    st.pyplot(fig)

    plt.close(fig)

    # Graph statistics
    col1, col2, col3 = st.columns(3)

    col1.metric("Graph Nodes", G.number_of_nodes())

    col2.metric("Graph Connections", G.number_of_edges())

    col3.metric("Evidence Records", len(EVIDENCE_RECORDS))

    st.divider()

    # Evidence table
    st.subheader("Evidence Records")

    evidence_df = pd.DataFrame(
        EVIDENCE_RECORDS,
        columns=[
            "Evidence ID",
            "Source",
            "Evidence Field",
            "Reported Value"
        ]
    )

    st.dataframe(
        evidence_df,
        use_container_width=True,
        hide_index=True
    )

    # Conflict detection
    st.subheader("Evidence Conflict Detection")

    st.error(
        "Conflict detected: Two sources report different income values."
    )

    st.write("Salary Slip: ₹11,00,000")

    st.write("Bank Statement: ₹12,00,000")

    st.warning(
        "Recommendation: Manual review is required."
    )

    st.info(
        "Graph relationships: Applicant → Evidence → Source; "
        "Evidence → Decision."
    )


# =====================================================
# 3. AUDIT HISTORY
# =====================================================

elif page == "Audit History":

    st.header("Decision Audit History")

    records = view_audit_records()

    if records:

        df = pd.DataFrame(
            records,
            columns=[
                "Decision ID",
                "Timestamp",
                "Applicant ID",
                "ML Decision",
                "Final Recommendation",
                "Confidence",
                "Reason"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.metric(
            "Total Decisions Recorded",
            len(df)
        )

    else:

        st.info("No audit records found. Analyze and save an application first.")


# =====================================================
# 4. OUTCOME FEEDBACK
# =====================================================

elif page == "Outcome Feedback":

    st.header("Outcome Feedback")

    st.write(
        "Record the actual repayment outcome to compare it "
        "with the original model prediction."
    )

    records = view_audit_records()

    if records:

        decision_options = {
            f"{record[0]} | {record[2]}": record[0]
            for record in records
        }

        selected = st.selectbox(
            "Select Decision ID",
            list(decision_options.keys())
        )

        actual_outcome = st.selectbox(
            "Actual Loan Outcome",
            ["repaid", "defaulted"]
        )

        source_name = st.selectbox(
            "Evidence Source",
            [
                "Bank Statement",
                "Salary Slip",
                "Credit Report",
                "Employment Record"
            ]
        )

        if st.button("Submit Feedback", type="primary"):

            decision_id = decision_options[selected]

            try:

                record_feedback(
                    decision_id=decision_id,
                    actual_outcome=actual_outcome,
                    source_name=source_name
                )

                # Check whether feedback was saved
                connection = sqlite3.connect(DATABASE)

                cursor = connection.cursor()

                cursor.execute(
                    """
                    SELECT actual_outcome
                    FROM outcome_feedback
                    WHERE decision_id = ?
                    """,
                    (decision_id,)
                )

                saved_feedback = cursor.fetchone()

                connection.close()

                if saved_feedback:

                    st.success(
                        "Feedback record exists for decision "
                        + decision_id
                    )

                    st.write(
                        "Actual outcome: "
                        + saved_feedback[0]
                    )

                else:

                    st.error(
                        "Feedback was not saved. Check the terminal for details."
                    )

            except Exception as error:

                st.error(f"Feedback error: {error}")

    else:

        st.info("Save a decision before submitting outcome feedback.")


# =====================================================
# 5. SOURCE RELIABILITY
# =====================================================

elif page == "Source Reliability":

    st.header("Evidence Source Reliability")

    try:

        connection = sqlite3.connect(DATABASE)

        df = pd.read_sql_query(
            """
            SELECT
                source_name,
                total_feedback,
                correct_feedback,
                reliability
            FROM source_reliability
            """,
            connection
        )

        connection.close()

        if not df.empty:

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("Source Agreement Scores")

            st.bar_chart(
                df.set_index("source_name")["reliability"]
            )

            st.caption(
                "Agreement scores are based on prediction and outcome "
                "comparisons associated with the selected source. "
                "They do not independently prove source accuracy."
            )

        else:

            st.info(
                "No feedback records available yet. "
                "Submit outcome feedback first."
            )

    except sqlite3.OperationalError:

        st.info(
            "The source reliability database has not been initialized yet."
        )


# =====================================================
# 6. ABOUT PROJECT
# =====================================================

elif page == "About Project":

    st.header("About TrustChain AI")

    st.markdown("""
    ### Explainable, Evidence-Driven AI Decision System

    TrustChain AI is an educational AI decision-support prototype
    designed to demonstrate transparent loan application analysis.

    ### Main Modules

    1. Machine Learning Decision Engine
    2. Evidence Graph and Conflict Detection
    3. Evidence-Adjusted Confidence Scoring
    4. SQLite Decision Audit Trail
    5. Outcome Feedback
    6. Error Attribution

    ### Technologies Used

    - Python
    - Pandas and NumPy
    - Scikit-learn
    - NetworkX
    - SQLite
    - Streamlit
    - Matplotlib

    ### Project Objectives

    - Improve decision transparency.
    - Identify missing and conflicting evidence.
    - Provide confidence scores.
    - Maintain traceable decision records.
    - Record actual outcomes for evaluation.
    - Investigate possible prediction errors.

    ### Dataset

    This prototype uses a synthetic loan application dataset
    for educational and demonstration purposes.

    ### Important

    This project is not intended for real-world lending decisions.
    """)


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "TrustChain AI | SNH'26 | Explainable AI Decision Support Prototype"
)
