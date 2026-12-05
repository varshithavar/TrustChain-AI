

\# TrustChain AI

\### Explainable, Evidence-Driven AI Decision System



TrustChain AI is an explainable AI prototype designed to demonstrate transparent, evidence-driven decision-making.



Instead of relying only on a machine learning prediction, the system combines model predictions with evidence verification, confidence adjustment, source feedback, and an audit trail.



\## Problem Statement



Traditional AI decision systems can produce predictions without clearly explaining the evidence behind them.



TrustChain AI addresses this challenge by:

\- Identifying missing evidence.

\- Detecting conflicting information from different sources.

\- Adjusting confidence based on evidence quality.

\- Recording decisions in an audit database.

\- Comparing predictions with actual outcomes.

\- Identifying possible contributors to incorrect predictions.



\## Key Features



1\. \*\*Machine Learning Decision Engine\*\*

&#x20;  - Logistic Regression classification.

&#x20;  - Predicts repayment default probability.

&#x20;  - Generates an initial decision.



2\. \*\*Evidence Graph\*\*

&#x20;  - Connects applicants, evidence records, sources, and decisions.

&#x20;  - Identifies missing and conflicting evidence.



3\. \*\*Evidence-Adjusted Confidence\*\*

&#x20;  - Considers model certainty.

&#x20;  - Evaluates evidence completeness.

&#x20;  - Penalizes conflicting information.

&#x20;  - Incorporates source agreement scores.



4\. \*\*Audit Trail\*\*

&#x20;  - Stores decisions in SQLite.

&#x20;  - Maintains decision history.

&#x20;  - Records confidence and recommendations.



5\. \*\*Outcome Feedback\*\*

&#x20;  - Compares predicted outcomes with actual repayment outcomes.

&#x20;  - Records feedback.

&#x20;  - Updates source-associated agreement scores.



6\. \*\*Error Attribution\*\*

&#x20;  - Identifies possible contributors such as data quality issues and model prediction errors.



7\. \*\*Interactive Dashboard\*\*

&#x20;  - Built using Streamlit.

&#x20;  - Provides six sections for interacting with the system.



\## System Architecture



```text

Applicant Information

&#x20;       |

&#x20;       v

Machine Learning Model

&#x20;       |

&#x20;       v

Initial Prediction

&#x20;       |

&#x20;       v

Evidence Verification

&#x20;       |

&#x20;       v

Evidence Graph

&#x20;       |

&#x20;       v

Confidence Adjustment

&#x20;       |

&#x20;       v

Final Recommendation

&#x20;       |

&#x20;       v

SQLite Audit Trail

&#x20;       |

&#x20;       v

Outcome Feedback

&#x20;       |

&#x20;       v

Source Agreement \& Error Attribution

```



\## Technology Stack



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



\## Dataset



The project uses a synthetic educational loan dataset containing 1,000 records.



Features include:

\- Income

\- Loan amount

\- Credit score

\- Employment years

\- Existing debt

\- Previous defaults



Target variable:

\- Repaid

\- Defaulted



Age is excluded from the model features.



\## Model Evaluation



The Logistic Regression model was evaluated using a stratified train-test split.



| Metric | Score |

|---|---:|

| Accuracy | 74.50% |

| Precision | 72.83% |

| Recall | 72.04% |

| F1 Score | 72.43% |



These results are from synthetic demonstration data and do not establish real-world lending performance.



\## Testing



Automated tests are implemented using Pytest.



Current verified results:

\- Decision engine: 2 tests passed.

\- Confidence score: 3 tests passed.

\- Total: 5 tests passed.



\## Project Structure



```text

TrustChain-AI/

│

├── data/

│   ├── raw/

│   └── processed/

│

├── models/

│

├── src/

│   ├── engine/

│   ├── evidence/

│   ├── feedback/

│   └── audit/

│

├── dashboard/

├── tests/

├── reports/

│

├── app.py

├── requirements.txt

└── README.md

```



\## Installation and Setup



Clone the repository:



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd TrustChain-AI

```



Create a virtual environment:



```bash

python -m venv venv

```



Activate it on Windows:



```bash

venv\\Scripts\\activate

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Generate the dataset and train the model:



```bash

python src/generate\_dataset.py

python src/train\_model.py

```



Run the dashboard:



```bash

streamlit run app.py

```



Open the local URL displayed in the terminal.



\## Dashboard Modules



1\. Loan Decision

2\. Evidence Analysis

3\. Audit History

4\. Outcome Feedback

5\. Source Reliability

6\. About Project



\## Limitations



\- The dataset is synthetic and intended for demonstration.

\- Evidence records and some conflicts are currently predefined demonstration examples.

\- Source agreement scores are based on recorded feedback and should not be interpreted as independently validated source accuracy.

\- Error attribution identifies possible contributors rather than proving causation.

\- This prototype is not intended for real financial or lending decisions.



\## Future Enhancements



\- Integrate real document extraction.

\- Build dynamic evidence ingestion.

\- Add explainability using SHAP.

\- Improve source verification.

\- Add role-based access control.

\- Deploy the application to a cloud platform.



\## Conclusion



TrustChain AI demonstrates how machine learning can be combined with evidence verification, explainable confidence adjustment, outcome feedback, and auditability to support more transparent AI-assisted decisions.



"# TrustChain-AI" 
