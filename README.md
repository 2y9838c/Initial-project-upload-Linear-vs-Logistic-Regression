# Comparative Study of Linear & Logistic Regression

**Course:** Introduction to Artificial Intelligence and Machine Learning  
**Instructor:** Eng. Yazed Elkholy  
**Project:** Comparative Study of Linear and Logistic Regression with Practical Implementation of Logistic Regression

---

## Project Overview

This repository contains a complete student project that:

1. Compares **Linear Regression** and **Logistic Regression** theoretically.
2. Implements a **Logistic Regression** classification model on a real cancer patients dataset.
3. Follows the exact workflow required by the course guidelines.

---

## Repository Structure

```
├── README.md
├── requirements.txt
├── .gitignore
├── cancer_dataset.csv                          # Original dataset
├── Logistic_Regression_Cancer_Project.ipynb    # Main notebook (Colab-ready)
├── logistic_regression_cancer.py               # Python script version
├── Presentation_Linear_vs_Logistic.pptx        # Project presentation
└── Project_Explanation_and_Guide.md            # Detailed Arabic explanation
```

---

## Dataset

- **Name:** Cancer Patients Dataset
- **Size:** 100 patients × 11 columns
- **Task:** Binary classification
- **Target:**
  - `1` = Deceased
  - `0` = Not Deceased (Remission / Under Treatment)

**Features used:** Age, Gender, Cancer_Type, Stage, Tumor_Size_cm, Treatment_Type, Smoking_Status, Family_History

> Note: `Survival_Months` was excluded to avoid data leakage.

---

## How to Run

### Option 1 – Google Colab (Recommended)

1. Upload `Logistic_Regression_Cancer_Project.ipynb` and `cancer_dataset.csv` to Colab.
2. Open the notebook and run all cells (`Runtime → Run all`).

### Option 2 – Locally

```bash
# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the script
python logistic_regression_cancer.py

# Or open the notebook with Jupyter
jupyter notebook Logistic_Regression_Cancer_Project.ipynb
```

---

## Required Workflow (Implemented)

| Step | Task                          | Status |
|------|-------------------------------|--------|
| 1    | Import libraries              | ✅     |
| 2    | Load the dataset              | ✅     |
| 3    | Explore the data              | ✅     |
| 4    | Select features and target    | ✅     |
| 5    | Split the data                | ✅     |
| 6    | Scale the features            | ✅     |
| 7    | Create and train the model    | ✅     |
| 8    | Make predictions + Evaluate   | ✅     |

---

## Model Details

- **Algorithm:** Logistic Regression (`sklearn.linear_model.LogisticRegression`)
- **Preprocessing:**
  - `StandardScaler` for numerical features
  - `OneHotEncoder` for categorical features
- **Class imbalance handling:** `class_weight='balanced'`
- **Train/Test split:** 75% / 25% with stratification
- **Evaluation metrics:** Accuracy, Confusion Matrix, Classification Report, ROC-AUC, Feature Coefficients

---

## Presentation Topics Covered

1. What is regression?
2. What is Linear Regression?
3. How does Linear Regression work?
4. What is Logistic Regression?
5. How does Logistic Regression work?
6. Main differences
7. Types of problems
8. Real-world applications
9. Practical example (this dataset)

---

## Important Notes

- The dataset is relatively small (100 samples). Performance metrics can vary.
- AI tools may be used as learning assistants, but every team member must be able to explain the work.
- No two teams should use the same dataset without instructor approval.

---

## Deliverables Checklist

- [x] Presentation (`.pptx`)
- [x] Dataset (`.csv`)
- [x] Python code (`.py` + Notebook)

---

**Good luck!**
