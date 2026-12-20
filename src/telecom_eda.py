
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
df = pd.read_csv(
    PROJECT_DIR / "data" / "processed" / "telecom_customers_cleaned.csv"
)

print("\n========== TELECOM CUSTOMER EDA ==========")


# 1. Overall churn distribution
print("\n--- OVERALL CHURN ---")
print(df["churn"].value_counts())

print("\n--- CHURN PERCENTAGE ---")
print((df["churn"].value_counts(normalize=True) * 100).round(2))

# 2. Churn by contract type
print("\n--- CHURN BY CONTRACT TYPE ---")
contract_churn = pd.crosstab(
    df["contract_type"],
    df["churn"],
    normalize="index"
) * 100

print(contract_churn.round(2))

# 3. Churn by internet service
print("\n--- CHURN BY INTERNET SERVICE ---")
internet_churn = pd.crosstab(
    df["internet_service"],
    df["churn"],
    normalize="index"
) * 100

print(internet_churn.round(2))

# 4. Average tenure by churn
print("\n--- AVERAGE TENURE BY CHURN ---")
print(df.groupby("churn")["tenure_months"].mean().round(2))

# 5. Average monthly charges by churn
print("\n--- AVERAGE MONTHLY CHARGES BY CHURN ---")
print(df.groupby("churn")["monthly_charges"].mean().round(2))
