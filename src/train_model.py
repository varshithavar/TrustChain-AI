
import pandas as pd
import joblib
import json

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# 1. Load dataset
df = pd.read_csv("data/raw/loan_applications.csv")

print("Dataset loaded:", df.shape)

# 2. Select input features
features = [
    "income",
    "loan_amount",
    "credit_score",
    "employment_years",
    "existing_debt",
    "previous_defaults"
]

X = df[features]

# 0 = Repaid, 1 = Defaulted
y = (df["repayment_status"] == "defaulted").astype(int)

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# 4. Create ML pipeline
model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(
        max_iter=2000,
        class_weight="balanced",
        random_state=42
    ))
])

# 5. Train model
print("\nTraining Logistic Regression...")
model.fit(X_train, y_train)

# 6. Predict
predictions = model.predict(X_test)

# 7. Evaluate
accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions, zero_division=0)
recall = recall_score(y_test, predictions, zero_division=0)
f1 = f1_score(y_test, predictions, zero_division=0)

print("\n========== MODEL RESULTS ==========")
print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1 Score:  {f1:.4f}")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=["Repaid", "Defaulted"],
    zero_division=0
))

# 8. Save model
Path("models").mkdir(exist_ok=True)

joblib.dump(model, "models/loan_model.pkl")

# 9. Save evaluation results
metrics = {
    "model": "Logistic Regression",
    "accuracy": float(accuracy),
    "precision": float(precision),
    "recall": float(recall),
    "f1_score": float(f1),
    "training_records": len(X_train),
    "testing_records": len(X_test),
    "features": features
}

with open("models/evaluation_metrics.json", "w") as file:
    json.dump(metrics, file, indent=4)

print("\nModel trained and saved successfully!")
print("Model: models/loan_model.pkl")
print("Metrics: models/evaluation_metrics.json")
