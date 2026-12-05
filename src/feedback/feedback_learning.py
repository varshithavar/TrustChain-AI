
import sqlite3
from pathlib import Path
from datetime import datetime

DATABASE = Path("data/trustchain_audit.db")


def create_feedback_table():
    DATABASE.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS outcome_feedback (
            feedback_id INTEGER PRIMARY KEY AUTOINCREMENT,
            decision_id TEXT UNIQUE,
            actual_outcome TEXT,
            recorded_at TEXT,
            FOREIGN KEY(decision_id)
                REFERENCES decision_audit(decision_id)
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS source_reliability (
            source_name TEXT PRIMARY KEY,
            total_feedback INTEGER DEFAULT 0,
            correct_feedback INTEGER DEFAULT 0,
            reliability REAL DEFAULT 1.0
        )
    """)

    connection.commit()
    connection.close()


def record_feedback(decision_id, actual_outcome, source_name):

    actual_outcome = actual_outcome.lower().strip()

    if actual_outcome not in ["repaid", "defaulted"]:
        print("Invalid outcome. Use repaid or defaulted.")
        return

    create_feedback_table()

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT model_probability
        FROM decision_audit
        WHERE decision_id = ?
    """, (decision_id,))

    decision = cursor.fetchone()

    if decision is None:
        print("Decision ID not found.")
        connection.close()
        return

    cursor.execute("""
        SELECT feedback_id
        FROM outcome_feedback
        WHERE decision_id = ?
    """, (decision_id,))

    if cursor.fetchone():
        print("Feedback already exists for this decision.")
        connection.close()
        return

    model_probability = decision[0]

    # Compare predicted outcome with actual outcome
    predicted_outcome = (
        "defaulted"
        if model_probability >= 0.5
        else "repaid"
    )

    is_correct = int(predicted_outcome == actual_outcome)

    # Store actual outcome
    cursor.execute("""
        INSERT INTO outcome_feedback
        (decision_id, actual_outcome, recorded_at)
        VALUES (?, ?, ?)
    """, (
        decision_id,
        actual_outcome,
        datetime.now().isoformat(timespec="seconds")
    ))

    # Get existing source statistics
    cursor.execute("""
        SELECT total_feedback, correct_feedback
        FROM source_reliability
        WHERE source_name = ?
    """, (source_name,))

    row = cursor.fetchone()

    if row is None:
        total_feedback = 0
        correct_feedback = 0
    else:
        total_feedback, correct_feedback = row

    total_feedback += 1
    correct_feedback += is_correct

    reliability = correct_feedback / total_feedback

    cursor.execute("""
        INSERT OR REPLACE INTO source_reliability
        (source_name, total_feedback, correct_feedback, reliability)
        VALUES (?, ?, ?, ?)
    """, (
        source_name,
        total_feedback,
        correct_feedback,
        reliability
    ))

    connection.commit()
    connection.close()

    print("Feedback saved successfully!")
    print("Predicted outcome:", predicted_outcome)
    print("Actual outcome:", actual_outcome)
    print("Prediction correct:", bool(is_correct))
    print("Source:", source_name)
    print("Updated agreement score:", round(reliability, 4))


def show_source_reliability():

    create_feedback_table()

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT source_name, total_feedback,
               correct_feedback, reliability
        FROM source_reliability
    """)

    print("\n===== SOURCE RELIABILITY =====")

    for record in cursor.fetchall():
        print(record)

    connection.close()


if __name__ == "__main__":

    decision_id = input("Enter Decision ID: ").strip()
    actual_outcome = input("Actual outcome (repaid/defaulted): ").strip()
    source_name = input("Evidence source name: ").strip()

    record_feedback(
        decision_id,
        actual_outcome,
        source_name
    )

    show_source_reliability()
