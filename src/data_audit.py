
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load telecom customer dataset
df = pd.read_csv(
    PROJECT_DIR / "data" / "raw" / "telecom_customers.csv"
)

# 1. Display the first five records
print("\n--- FIRST 5 RECORDS ---")
print(df.head())

# 2. Check the number of rows and columns
print("\n--- DATASET SHAPE ---")
print(df.shape)

# 3. Check column names and data types
print("\n--- DATASET INFORMATION ---")
df.info()

# 4. Generate statistics for numerical columns
print("\n--- NUMERICAL SUMMARY ---")
print(df.describe())
