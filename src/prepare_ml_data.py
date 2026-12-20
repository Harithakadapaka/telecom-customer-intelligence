
from pathlib import Path

import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
    roc_auc_score,
    precision_score,
    recall_score,
    f1_score
)


# =====================================
# PROJECT PATH
# =====================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

REPORTS_DIR = PROJECT_DIR / "reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)


# =====================================
# LOAD DATASET
# =====================================

df = pd.read_csv(
    PROJECT_DIR / "data" / "processed" / "telecom_customers_cleaned.csv"
)

print("FIRST FIVE ROWS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nCHURN DISTRIBUTION")
print(df["churn"].value_counts())


# =====================================
# PREPARE DATA FOR MACHINE LEARNING
# =====================================

df_ml = df.dropna(
    subset=["tenure_months", "monthly_charges"]
).copy()

print("\nDATASET AFTER REMOVING MISSING VALUES")
print("Original records:", len(df))
print("Records after cleaning:", len(df_ml))
print("Records removed:", len(df) - len(df_ml))

print("\nMISSING VALUES AFTER CLEANING")
print(df_ml.isnull().sum())

print("\nCHURN DISTRIBUTION AFTER CLEANING")
print(df_ml["churn"].value_counts())


# =====================================
# SEPARATE FEATURES AND TARGET
# =====================================

# X contains customer information used for prediction.
# y contains the actual churn status.

X = df_ml.drop(columns=["customer_id", "churn"])
y = df_ml["churn"]

print("\nFEATURES (X)")
print(X.head())

print("\nTARGET (y)")
print(y.head())

print("\nFEATURE SHAPE")
print(X.shape)

print("\nTARGET SHAPE")
print(y.shape)

print("\nFEATURE COLUMN NAMES")
print(X.columns.tolist())


# =====================================
# TRAIN-TEST SPLIT
# =====================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTRAINING DATA SHAPE")
print(X_train.shape)

print("\nTESTING DATA SHAPE")
print(X_test.shape)

print("\nTRAINING TARGET DISTRIBUTION")
print(y_train.value_counts())

print("\nTESTING TARGET DISTRIBUTION")
print(y_test.value_counts())


# =====================================
# IDENTIFY CATEGORICAL AND NUMERICAL COLUMNS
# =====================================

categorical_columns = X.select_dtypes(
    include=["object", "str"]
).columns.tolist()

numerical_columns = X.select_dtypes(
    include=["number"]
).columns.tolist()

print("\nCATEGORICAL COLUMNS")
print(categorical_columns)

print("\nNUMERICAL COLUMNS")
print(numerical_columns)


# =====================================
# PREPROCESSING
# =====================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_columns
        ),
        (
            "numerical",
            StandardScaler(),
            numerical_columns
        )
    ]
)


# =====================================
# ORIGINAL LOGISTIC REGRESSION MODEL
# =====================================

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            LogisticRegression(max_iter=2000)
        )
    ]
)

model.fit(X_train, y_train)

print("\nORIGINAL MODEL TRAINING COMPLETED!")


# =====================================
# BALANCED LOGISTIC REGRESSION MODEL
# =====================================

model_balanced = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            LogisticRegression(
                max_iter=2000,
                class_weight="balanced"
            )
        )
    ]
)

model_balanced.fit(X_train, y_train)

print("\nBALANCED MODEL TRAINING COMPLETED!")


# =====================================
# EVALUATE BALANCED MODEL
# =====================================

y_pred_balanced = model_balanced.predict(X_test)

print("\nBALANCED MODEL ACCURACY")
print(accuracy_score(y_test, y_pred_balanced))

print("\nBALANCED MODEL CONFUSION MATRIX")
print(
    confusion_matrix(
        y_test,
        y_pred_balanced,
        labels=["No", "Yes"]
    )
)

print("\nBALANCED MODEL CLASSIFICATION REPORT")
print(
    classification_report(
        y_test,
        y_pred_balanced
    )
)


# =====================================
# ROC-AUC COMPARISON
# =====================================

yes_index_original = list(model.classes_).index("Yes")

y_prob_original = model.predict_proba(X_test)[
    :, yes_index_original
]

auc_original = roc_auc_score(
    (y_test == "Yes").astype(int),
    y_prob_original
)


yes_index_balanced = list(model_balanced.classes_).index("Yes")

y_prob_balanced = model_balanced.predict_proba(X_test)[
    :, yes_index_balanced
]

auc_balanced = roc_auc_score(
    (y_test == "Yes").astype(int),
    y_prob_balanced
)

print("\nROC-AUC COMPARISON")
print("Original model:", round(auc_original, 3))
print("Balanced model:", round(auc_balanced, 3))


# =====================================
# EXPERIMENT WITH 40% THRESHOLD
# =====================================

threshold = 0.40

y_pred_40 = (
    y_prob_balanced >= threshold
).astype(int)

y_pred_40 = [
    "Yes" if prediction == 1 else "No"
    for prediction in y_pred_40
]

print("\nRESULTS AT 40% THRESHOLD")

print(
    confusion_matrix(
        y_test,
        y_pred_40,
        labels=["No", "Yes"]
    )
)

print(
    classification_report(
        y_test,
        y_pred_40
    )
)


# =====================================
# MODEL PERFORMANCE COMPARISON
# =====================================

models = {
    "Original Logistic Regression": model,
    "Balanced Logistic Regression": model_balanced
}

results = []

for model_name, current_model in models.items():

    predictions = current_model.predict(X_test)

    yes_index = list(current_model.classes_).index("Yes")

    probabilities = current_model.predict_proba(X_test)[
        :, yes_index
    ]

    results.append({
        "Model": model_name,

        "Accuracy": accuracy_score(
            y_test,
            predictions
        ),

        "Precision": precision_score(
            y_test,
            predictions,
            pos_label="Yes"
        ),

        "Recall": recall_score(
            y_test,
            predictions,
            pos_label="Yes"
        ),

        "F1 Score": f1_score(
            y_test,
            predictions,
            pos_label="Yes"
        ),

        "ROC-AUC": roc_auc_score(
            (y_test == "Yes").astype(int),
            probabilities
        )
    })

    print("\n", model_name)

    print(
        confusion_matrix(
            y_test,
            predictions,
            labels=["No", "Yes"]
        )
    )


comparison_df = pd.DataFrame(results)

print("\nMODEL PERFORMANCE COMPARISON")
print(
    comparison_df.round(3).to_string(index=False)
)

comparison_df.to_csv(
    PROJECT_DIR / "reports" / "model_comparison.csv",
    index=False
)

print("\nMODEL COMPARISON REPORT SAVED!")


# =====================================
# FIRST CUSTOMER CHURN PREDICTION
# =====================================

customer = X_test.iloc[[0]]

actual_status = y_test.iloc[0]

prediction = model_balanced.predict(customer)[0]

yes_index = list(model_balanced.classes_).index("Yes")

churn_probability = model_balanced.predict_proba(
    customer
)[0][yes_index]

print("\nCUSTOMER CHURN PREDICTION")
print("-------------------------")

print("Actual churn status:", actual_status)
print("Predicted churn status:", prediction)
print(
    "Churn probability:",
    round(churn_probability * 100, 2),
    "%"
)


# =====================================
# PREDICT CHURN FOR 10 CUSTOMERS
# =====================================

customers = X_test.iloc[:10]

predictions = model_balanced.predict(customers)

yes_index = list(model_balanced.classes_).index("Yes")

probabilities = model_balanced.predict_proba(
    customers
)[:, yes_index]

risk_categories = [
    "Low" if p < 0.30
    else "Medium" if p < 0.60
    else "High"
    for p in probabilities
]

prediction_report = pd.DataFrame({
    "Actual Churn": y_test.iloc[:10].values,
    "Predicted Churn": predictions,
    "Churn Probability (%)": (
        probabilities * 100
    ).round(2),
    "Risk Category": risk_categories
})

print("\n10 CUSTOMER CHURN PREDICTIONS")
print(
    prediction_report.to_string(index=False)
)


# =====================================
# REUSABLE CUSTOMER PREDICTION FUNCTION
# =====================================

def predict_customer_churn(customer_data):

    prediction = model_balanced.predict(
        customer_data
    )[0]

    yes_index = list(model_balanced.classes_).index("Yes")

    probability = model_balanced.predict_proba(
        customer_data
    )[0][yes_index]

    if probability < 0.30:
        risk = "Low"

    elif probability < 0.60:
        risk = "Medium"

    else:
        risk = "High"

    return {
        "Predicted Churn": prediction,
        "Churn Probability": float(
            round(probability * 100, 2)
        ),
        "Risk Category": risk
    }


customer = X_test.iloc[[0]]

result = predict_customer_churn(customer)

print("\nREUSABLE CUSTOMER PREDICTION")
print(result)


# =====================================
# EXPORT 10 CUSTOMER PREDICTIONS
# =====================================

customers = X_test.iloc[:10]

predictions = model_balanced.predict(customers)

yes_index = list(model_balanced.classes_).index("Yes")

probabilities = model_balanced.predict_proba(
    customers
)[:, yes_index]

risk_categories = [
    "Low" if p < 0.30
    else "Medium" if p < 0.60
    else "High"
    for p in probabilities
]

customer_report = customers.copy()

customer_report.insert(
    0,
    "customer_id",
    df_ml.loc[customers.index, "customer_id"].values
)

customer_report["Actual Churn"] = y_test.iloc[:10].values

customer_report["Predicted Churn"] = predictions

customer_report["Churn Probability (%)"] = (
    probabilities * 100
).round(2)

customer_report["Risk Category"] = risk_categories

customer_report.to_csv(
    PROJECT_DIR / "reports" / "customer_churn_predictions.csv",
    index=False
)

print("\n10 CUSTOMER PREDICTIONS EXPORTED!")


# =====================================
# EXPORT ALL TEST CUSTOMER PREDICTIONS
# =====================================

predictions = model_balanced.predict(X_test)

yes_index = list(model_balanced.classes_).index("Yes")

probabilities = model_balanced.predict_proba(
    X_test
)[:, yes_index]

risk_categories = [
    "Low" if p < 0.30
    else "Medium" if p < 0.60
    else "High"
    for p in probabilities
]

customer_report = X_test.copy()

customer_report.insert(
    0,
    "customer_id",
    df_ml.loc[X_test.index, "customer_id"].values
)

customer_report["Actual Churn"] = y_test.values

customer_report["Predicted Churn"] = predictions

customer_report["Churn Probability (%)"] = (
    probabilities * 100
).round(2)

customer_report["Risk Category"] = risk_categories

customer_report.to_csv(
    PROJECT_DIR / "reports" / "customer_churn_predictions_all.csv",
    index=False
)

print("\nALL CUSTOMER PREDICTIONS EXPORTED!")

print("Total customers:", len(customer_report))

print("\nRISK CATEGORY DISTRIBUTION")
print(
    customer_report["Risk Category"].value_counts()
)
