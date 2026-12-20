
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
df = pd.read_csv(
    PROJECT_DIR / "data" / "processed" / "telecom_customers_cleaned.csv"
)

# Create reports folder if it doesn't exist
REPORTS_DIR = PROJECT_DIR / "reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# Set chart style
sns.set_theme(style="whitegrid")


# 1. Overall churn distribution
churn_counts = df["churn"].value_counts()

plt.figure(figsize=(8, 5))
sns.barplot(x=churn_counts.index, y=churn_counts.values)

plt.title("Telecom Customer Churn Distribution")
plt.xlabel("Customer Churn")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig(REPORTS_DIR / "churn_distribution.png", dpi=300)
plt.show()
plt.close()


# 2. Churn by contract type
plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="contract_type", hue="churn")

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig(REPORTS_DIR / "churn_by_contract.png", dpi=300)
plt.show()
plt.close()


# 3. Monthly charges by churn
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="churn", y="monthly_charges")

plt.title("Monthly Charges by Customer Churn")
plt.xlabel("Customer Churn")
plt.ylabel("Monthly Charges")

plt.tight_layout()
plt.savefig(REPORTS_DIR / "monthly_charges_by_churn.png", dpi=300)
plt.show()
plt.close()


# 4. Customer tenure distribution
plt.figure(figsize=(9, 5))
sns.histplot(data=df, x="tenure_months", bins=20, kde=True)

plt.title("Distribution of Customer Tenure")
plt.xlabel("Tenure (Months)")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig(
    REPORTS_DIR / "customer_tenure_distribution.png",
    dpi=300
)
plt.show()
plt.close()


print("\nAll four charts saved successfully!")
print(f"Chart location: {REPORTS_DIR}")
