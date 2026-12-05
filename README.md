# 🔗 TrustChain AI

### Explainable, Evidence-Driven AI Decision System

TrustChain AI is an explainable AI prototype designed to demonstrate transparent, evidence-driven decision-making.

Instead of relying only on a machine learning prediction, the system combines model predictions with evidence verification, confidence adjustment, source feedback, and an audit trail.

## 🎯 Problem Statement

Traditional AI decision systems can produce predictions without clearly explaining the evidence behind them.

TrustChain AI addresses this challenge by:

- Identifying missing evidence.
- Detecting conflicting information from different sources.
- Adjusting confidence based on evidence quality.
- Recording decisions in an audit database.
- Comparing predictions with actual outcomes.
- Identifying possible contributors to incorrect predictions.

## 🚀 Key Features

### 1. Machine Learning Decision Engine
- Logistic Regression classification.
- Predicts repayment default probability.
- Generates an initial decision.

### 2. Evidence Graph
- Connects applicants, evidence records, sources, and decisions.
- Identifies missing and conflicting evidence.
- Uses NetworkX to represent evidence relationships.

### 3. Evidence-Adjusted Confidence
- Considers model certainty.
- Evaluates evidence completeness.
- Penalizes conflicting information.
- Incorporates source agreement scores.

### 4. Audit Trail
- Stores decisions in SQLite.
- Maintains decision history.
- Records confidence and recommendations.

### 5. Outcome Feedback
- Compares predicted outcomes with actual repayment outcomes.
- Records feedback.
- Updates source-associated agreement scores.

### 6. Error Attribution
- Identifies possible contributors such as data quality issues and model prediction errors.
- Provides an understandable explanation of potential prediction errors.

### 7. Interactive Dashboard
- Developed using Streamlit.
- Provides six interactive sections for exploring the system.

## 🏗️ System Architecture

```text
          Applicant Information
                   |
                   v
          Machine Learning Model
                   |
                   v
            Initial Prediction
                   |
                   v
          Evidence Verification
                   |
                   v
              Evidence Graph
                   |
                   v
          Confidence Adjustment
                   |
                   v
            Final Recommendation
                   |
                   v
             SQLite Audit Trail
                   |
                   v
             Outcome Feedback
                   |
                   v
       Source Agreement & Error Attribution
```

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Evidence Graph | NetworkX |
| Database | SQLite |
| Dashboard | Streamlit |
| Visualization | Matplotlib, Plotly |
| Testing | Pytest |
| Model Storage | Joblib |

## 📊 Dataset

The project uses a synthetic educational loan dataset containing 1,000 records.

**Features:**
- Income
- Loan amount
- Credit score
- Employment years
- Existing debt
- Previous defaults

**Target variable:**
- Repaid
- Defaulted

Age is excluded from the model features.

## 📈 Model Evaluation

The Logistic Regression model was evaluated using a stratified train-test split.

| Metric | Score |
|---|---:|
| Accuracy | 74.50% |
| Precision | 72.83% |
| Recall | 72.04% |
| F1 Score | 72.43% |

These results are obtained from synthetic demonstration data and do not establish real-world lending performance.

## 🧪 Testing

Automated tests are implemented using Pytest.

**Verified test results:**

- Decision engine: 2 tests passed.
- Confidence score: 3 tests passed.
- **Total: 5 tests passed.**

Run the tests using:

```bash
pytest -v
```

## 📁 Project Structure

```text
TrustChain-AI/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── trustchain_audit.db
│
├── models/
│   ├── loan_model.pkl
│   └── evaluation_metrics.json
│
├── src/
│   ├── engine/
│   │   ├── decision_engine.py
│   │   └── confidence_score.py
│   │
│   ├── evidence/
│   │   └── evidence_graph.py
│   │
│   ├── feedback/
│   │   ├── feedback_learning.py
│   │   └── error_attribution.py
│   │
│   ├── audit/
│   │   └── audit_trail.py
│   │
│   ├── generate_dataset.py
│   └── train_model.py
│
├── tests/
│   ├── test_decision_engine.py
│   └── test_confidence_score.py
│
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/varshithavar/TrustChain-AI.git
cd TrustChain-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Generate the dataset

```bash
python src/generate_dataset.py
```

### 6. Train the machine learning model

```bash
python src/train_model.py
```

### 7. Run automated tests

```bash
pytest -v
```

### 8. Launch the dashboard

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

`http://localhost:8501`

## 🖥️ Dashboard Modules

The interactive dashboard contains six sections:

1. Loan Decision
2. Evidence Analysis
3. Audit History
4. Outcome Feedback
5. Source Reliability
6. About Project

## ⚠️ Limitations

- The dataset is synthetic and intended for demonstration.
- Evidence records and some conflicts are currently predefined demonstration examples.
- Source agreement scores are based on recorded feedback and should not be interpreted as independently validated source accuracy.
- Evidence-adjusted confidence is a heuristic score, not a statistically calibrated probability.
- Error attribution identifies possible contributors rather than proving causation.
- This prototype is not intended for real financial or lending decisions.

## 🔮 Future Enhancements

- Integrate real document extraction.
- Build dynamic evidence ingestion.
- Add explainability using SHAP.
- Improve source verification.
- Add role-based access control.
- Deploy the application to a cloud platform.

## 🏁 Conclusion

TrustChain AI demonstrates how machine learning can be combined with evidence verification, explainable confidence adjustment, outcome feedback, and auditability to support more transparent AI-assisted decisions.

The project highlights the importance of making AI decisions more understandable, traceable, and accountable.

---

**Repository:** https://github.com/varshithavar/TrustChain-AI

**Project:** TrustChain AI

**Purpose:** Educational and hackathon demonstration.
