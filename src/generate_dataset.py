
import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)
N = 1000

age = np.random.randint(21, 61, N)
income = np.random.randint(200000, 2000000, N)
loan_amount = np.random.randint(50000, 1500000, N)
credit_score = np.random.randint(300, 851, N)
employment_years = np.random.randint(0, 31, N)
existing_debt = np.random.randint(0, 500000, N)

previous_defaults = np.random.choice(
    [0, 1, 2, 3], N, p=[0.75, 0.15, 0.07, 0.03]
)

debt_ratio = existing_debt / income
loan_ratio = loan_amount / income

risk_score = (
    -2.0
    + 0.008 * (650 - credit_score)
    + 2.0 * debt_ratio
    + 0.8 * loan_ratio
    + 0.7 * previous_defaults
    - 0.025 * employment_years
)

default_probability = 1 / (1 + np.exp(-risk_score))

defaulted = np.random.binomial(1, default_probability)

repayment_status = np.where(
    defaulted == 1, "defaulted", "repaid"
)

df = pd.DataFrame({
    "applicant_id": [f"APP{i:04d}" for i in range(1, N + 1)],
    "age": age,
    "income": income,
    "loan_amount": loan_amount,
    "credit_score": credit_score,
    "employment_years": employment_years,
    "existing_debt": existing_debt,
    "previous_defaults": previous_defaults,
    "repayment_status": repayment_status
})

output = Path("data/raw/loan_applications.csv")
output.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output, index=False)

print("Dataset generated successfully!")
print("Total records:", len(df))
print(df.head())
print("\nRepayment distribution:")
print(df["repayment_status"].value_counts())
print("\nSaved to:", output)
