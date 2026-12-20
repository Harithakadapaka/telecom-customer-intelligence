
from pathlib import Path
import pandas as pd
import numpy as np

# Project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent


# Load original dataset
df = pd.read_csv(
    PROJECT_DIR / "data" / "raw" / "telecom_customers.csv"
)

print("Original dataset:", df.shape)

# Step 1: Handle missing payment methods
df["payment_method"] = df["payment_method"].fillna("Unknown")

# Step 2: Treat negative tenure as invalid
df.loc[df["tenure_months"] < 0, "tenure_months"] = np.nan

# Step 3: Keep missing monthly charges as NaN
# We will investigate and handle these later.

# Step 4: Check remaining missing values
print("\n--- MISSING VALUES AFTER CLEANING ---")
print(df.isnull().sum())

# Step 5: Check invalid tenure
print("\n--- INVALID TENURE AFTER CLEANING ---")
print((df["tenure_months"] < 0).sum())

# Step 6: Check payment method
print("\n--- PAYMENT METHOD DISTRIBUTION ---")
print(df["payment_method"].value_counts())

# Step 7: Save cleaned dataset
output_path = (
    PROJECT_DIR / "data" / "processed" / "telecom_customers_cleaned.csv"
)

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Saved location:", output_path)
print("Cleaned dataset:", df.shape)
