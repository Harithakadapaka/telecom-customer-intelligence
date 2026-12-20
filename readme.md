# Telecom Customer Intelligence & Churn Prediction

## Project Overview

This project analyzes telecom customer data to understand customer churn, identify factors associated with churn, and predict customers who may be at risk of leaving.

The goal is to turn customer data into useful business insights that can support customer retention strategies.

**Dataset:** 5,000 synthetic telecom customer records.

## Project Objectives

- Analyze customer churn patterns.
- Identify customer segments with higher churn rates.
- Explore relationships between customer tenure, contract type, internet service, and churn.
- Perform SQL-based business analysis.
- Build a machine learning model to predict customer churn.
- Create interactive Power BI dashboards.
- Generate actionable customer retention recommendations.

## Tools & Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- PostgreSQL and pgAdmin
- Power BI
- SQL

## Project Structure

```text
telecom_ai_analyst_starter/
|
+-- data/
|   +-- raw/
|   |   +-- telecom_customers.csv
|   +-- processed/
|   |   +-- telecom_customers_cleaned.csv
|   +-- data_dictionary.csv
|
+-- docs/
|   +-- original_assignment.md
|
+-- powerbi/
|   +-- AI-Powered Telecom Customer Intelligence.pbix
|   +-- Telecom_Customer_Churn_Risk_Dashboard.pbix
|
+-- reports/
|   +-- churn_by_contract.png
|   +-- churn_distribution.png
|   +-- customer_churn_predictions.csv
|   +-- customer_churn_predictions_all.csv
|   +-- customer_tenure_distribution.png
|   +-- model_comparison.csv
|   +-- monthly_charges_by_churn.png
|
+-- sql/
|   +-- telecom_customer_analysis.sql
|
+-- src/
|   +-- Clean_telecom_data.py
|   +-- data_audit.py
|   +-- data_Quality_Check.py
|   +-- prepare_ml_data.py
|   +-- telecom_eda.py
|   +-- telecom_visualization.py
|
+-- .gitignore
+-- readme.md
+-- requirements.txt
```

## Key Business Insights

- Overall customer churn rate: approximately 26.18%.
- Month-to-month customers have a higher churn rate (33.61%) than customers on longer contracts.
- Fiber optic customers show a higher churn rate (34.23%) than DSL customers.
- Customers who churn have a lower average tenure (26.70 months) than customers who remain (38.95 months).
- Customers who churn have higher average monthly charges (83.63) than customers who remain (74.82).

These findings show associations in the dataset, not proof of cause and effect.

## Machine Learning

A Logistic Regression model was developed to predict customer churn.

The project compares:
- Original Logistic Regression model.
- Class-balanced Logistic Regression model.

### Model Comparison

| Metric | Original Model | Balanced Model |
|---|---:|---:|
| Accuracy | 76.1% | 68.4% |
| Precision | 58.9% | 43.2% |
| Recall | 28.0% | 65.9% |
| F1-score | 37.9% | 52.2% |
| ROC-AUC | 73.7% | 73.7% |

The balanced model identifies more customers who are likely to churn, although it also produces more false positives.

## Power BI Dashboards

Two Power BI dashboards were developed:

1. Telecom Customer Churn Risk Dashboard
2. AI-Powered Telecom Customer Intelligence

The dashboards help explore customer churn patterns, customer segments, and retention opportunities.

## Business Recommendations

Based on the analysis:

- Consider targeted retention offers for month-to-month customers.
- Explore incentives that encourage longer-term contracts.
- Provide early technical and installation support to new customers.
- Consider loyalty rewards for long-term customers.
- Investigate the reasons behind higher churn among fiber optic customers.

These recommendations should be tested and evaluated before implementation.

## How to Run the Project

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Open the project folder

```bash
cd telecom_ai_analyst_starter
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Python scripts

Run the scripts from the project root:

```bash
python src/data_audit.py
python src/data_Quality_Check.py
python src/Clean_telecom_data.py
python src/telecom_eda.py
python src/telecom_visualization.py
python src/prepare_ml_data.py
```

### 5. SQL Analysis

Import the dataset into PostgreSQL and execute the queries in:

`sql/telecom_customer_analysis.sql`

### 6. Power BI

Open the `.pbix` files in the `powerbi/` folder using Power BI Desktop.

## Dataset Disclaimer

This project uses synthetic educational data. The results are intended for learning and demonstration purposes and should not be interpreted as findings about an actual telecom company.

## Skills Demonstrated

- Data cleaning and preprocessing
- Exploratory data analysis
- SQL querying and business analysis
- Data visualization
- Machine learning classification
- Model evaluation
- Power BI dashboard development
- Business insight generation
