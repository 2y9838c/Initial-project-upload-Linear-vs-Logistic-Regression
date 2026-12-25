"""
Practical Implementation of Logistic Regression
Course: Introduction to Artificial Intelligence and Machine Learning
Instructor: Eng. Yazed Elkholy

Dataset : Cancer patients data
Task    : Binary classification (Deceased vs Not Deceased)
"""

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
    roc_auc_score
)

# ============================================================
# 1. Import libraries  (done above)
# ============================================================

# ============================================================
# 2. Load the dataset
# ============================================================
df = pd.read_csv("cancer_dataset.csv")
print(f"Dataset shape: {df.shape}")
print(df.head(), "\n")

# ============================================================
# 3. Explore the data (basic)
# ============================================================
print("Missing values:")
print(df.isnull().sum(), "\n")
print("Original Outcome distribution:")
print(df["Outcome"].value_counts(), "\n")

# ============================================================
# Create binary target
# ============================================================
df["Target"] = (df["Outcome"] == "Deceased").astype(int)
print("Binary Target (1=Deceased, 0=Not):")
print(df["Target"].value_counts(), "\n")

# ============================================================
# 4. Select features and target
# ============================================================
# Drop identifier, original target, and Survival_Months (leakage)
X = df.drop(columns=["Patient_ID", "Outcome", "Survival_Months", "Target"])
y = df["Target"]

numerical_features = ["Age", "Tumor_Size_cm"]
categorical_features = [
    "Gender", "Cancer_Type", "Stage",
    "Treatment_Type", "Smoking_Status", "Family_History"
]

print("Selected features:", X.columns.tolist())

# ============================================================
# 5. Split the data
# ============================================================
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)
print(f"\nTrain size: {X_train.shape[0]} | Test size: {X_test.shape[0]}")

# ============================================================
# 6 & 7. Scale + Create and train the model (Pipeline)
# ============================================================
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numerical_features),
        ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), categorical_features)
    ]
)

model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(
        max_iter=2000,
        class_weight="balanced",
        random_state=42,
        solver="lbfgs"
    ))
])

model.fit(X_train, y_train)
print("\nModel trained successfully.")

# ============================================================
# 8. Make predictions & evaluate
# ============================================================
y_pred = model.predict(X_test)
y_proba = model.predict_proba(X_test)[:, 1]

print(f"\nAccuracy : {accuracy_score(y_test, y_pred):.4f}")
print(f"AUC      : {roc_auc_score(y_test, y_proba):.4f}")

print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["Not Deceased", "Deceased"]))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nDone.")
