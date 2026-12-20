from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load dataset
df = pd.read_csv(
    PROJECT_DIR / "data" / "raw" / "telecom_customers.csv"
)

# 1. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 2. Check missing values percentage
print("\n--- MISSING VALUE PERCENTAGE ---")
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage.round(2))

# 3. Check duplicate rows
print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

# 4. Check duplicate customer IDs
print("\n--- DUPLICATE CUSTOMER IDS ---")
print(df["customer_id"].duplicated().sum())

# 5. Check numerical columns
print("\n--- NUMERICAL COLUMN SUMMARY ---")
print(df[["tenure_months", "monthly_charges", "total_charges"]].describe())

# 6. Check churn distribution
print("\n--- CHURN DISTRIBUTION ---")
print(df["churn"].value_counts())

# 7. Check churn percentage
print("\n--- CHURN PERCENTAGE ---")
print((df["churn"].value_counts(normalize=True) * 100).round(2))

# 8. Find customers with negative tenure
print("\n--- INVALID TENURE RECORDS ---")
invalid_tenure = df[df["tenure_months"] < 0]

print(invalid_tenure[["customer_id", "tenure_months"]])
print("Total invalid records:", len(invalid_tenure))



# 9. Display all records with missing values
print("\n--- CUSTOMERS WITH MISSING VALUES ---")

missing_records = df[df.isnull().any(axis=1)]

print(missing_records.to_string(index=False))

# 10. Display customers with invalid tenure
print("\n--- CUSTOMERS WITH INVALID TENURE ---")

invalid_records = df[df["tenure_months"] < 0]

print(invalid_records.to_string(index=False))

# 11. Check whether missing values and invalid tenure overlap
print("\n--- OVERLAPPING DATA QUALITY ISSUES ---")

problem_records = df[
    df.isnull().any(axis=1) |
    (df["tenure_months"] < 0)
]

print("Total affected records:", len(problem_records))
print("Unique affected customers:", problem_records["customer_id"].nunique())


print("\n--- DUPLICATE CUSTOMER ID RECORDS ---")

duplicate_customers = df[
    df["customer_id"].duplicated(keep=False)
]

print(duplicate_customers)

duplicate_id_percentage = (
    df["customer_id"].duplicated().sum() / len(df)
) * 100

print(
    "Duplicate customer ID percentage:",
    round(duplicate_id_percentage, 2),
    "%"
)