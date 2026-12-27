from pathlib import Path
import numpy as np
import pandas as pd

OUT = Path("data/customers.csv")
OUT.parent.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)
n = 5000
tenure = rng.integers(1, 73, n)
contract = rng.choice(["Month-to-month", "One year", "Two year"], n, p=[0.55, 0.30, 0.15])
support = rng.integers(0, 10, n)
monthly = rng.integers(300, 1500, n).astype(float)
internet = rng.choice(["Fiber", "DSL", "No internet"], n)
age = rng.integers(18, 76, n)
gender = rng.choice(["Male", "Female"], n)

# Synthetic churn probabilities for a practice dataset; not real customer findings.
p = 0.08 + (contract == "Month-to-month") * 0.25 + (support >= 5) * 0.20 + (tenure < 12) * 0.15
p = np.clip(p, 0.02, 0.90)
churn = np.where(rng.random(n) < p, "Yes", "No")

df = pd.DataFrame({
    "customer_id": [f"CUST{i:05d}" for i in range(1, n + 1)],
    "age": age,
    "gender": gender,
    "tenure_months": tenure,
    "contract_type": contract,
    "internet_service": internet,
    "monthly_charges": monthly,
    "support_calls": support,
    "churn": churn
})
df["total_charges"] = df["monthly_charges"] * df["tenure_months"]
df.to_csv(OUT, index=False)
print(f"Created {len(df):,} synthetic customer rows at {OUT}")
print("Important: this is simulated data, not a real telecom company's customer data.")
