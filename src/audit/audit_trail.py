import sqlite3
import json
from datetime import datetime
from pathlib import Path
import uuid


DATABASE = Path("data/trustchain_audit.db")


def create_database():
    DATABASE.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS decision_audit (
            decision_id TEXT PRIMARY KEY,
            timestamp TEXT,
            applicant_id TEXT,
            application TEXT,
            model_probability REAL,
            original_decision TEXT,
            final_recommendation TEXT,
            confidence REAL,
            reason TEXT,
            evidence_conflicts TEXT,
            missing_fields TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_decision(
    application,
    model_probability,
    original_decision,
    final_recommendation,
    confidence,
    reason,
    evidence_conflicts=None,
    missing_fields=None
):
    create_database()

    decision_id = str(uuid.uuid4())[:8]
    timestamp = datetime.now().isoformat(timespec="seconds")

    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        INSERT INTO decision_audit VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        )
    """, (
        decision_id,
        timestamp,
        application.get("applicant_id", "DEMO-001"),
        json.dumps(application),
        model_probability,
        original_decision,
        final_recommendation,
        confidence,
        reason,
        json.dumps(evidence_conflicts or {}),
        json.dumps(missing_fields or [])
    ))

    connection.commit()
    connection.close()

    return decision_id


def view_audit_records():
    create_database()

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT decision_id, timestamp, applicant_id,
               original_decision, final_recommendation,
               confidence, reason
        FROM decision_audit
        ORDER BY timestamp DESC
    """)

    records = cursor.fetchall()
    connection.close()

    return records


if __name__ == "__main__":

    sample_application = {
        "applicant_id": "DEMO-001",
        "income": 1200000,
        "loan_amount": 300000,
        "credit_score": 750,
        "employment_years": 5,
        "existing_debt": 50000,
        "previous_defaults": 0
    }

    decision_id = save_decision(
        application=sample_application,
        model_probability=0.0976,
        original_decision="APPROVE",
        final_recommendation="MANUAL_REVIEW",
        confidence=0.767,
        reason="Conflicting income evidence requires verification",
        evidence_conflicts={
            "income": ["1100000", "1200000"]
        },
        missing_fields=[]
    )

    print("\n===== TRUSTCHAIN AI: AUDIT TRAIL =====")
    print("Decision saved successfully!")
    print("Decision ID:", decision_id)

    print("\nSaved audit records:")

    for record in view_audit_records():
        print(record)