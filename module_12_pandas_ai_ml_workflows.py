import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

print("=" * 70)
print("MODULE 12: PANDAS FOR AI/ML WORKFLOWS")
print("=" * 70)


# Sample Dataset
df = pd.DataFrame({
    "Student": [
        "Sakshi", "Priya", "Aakanksha", "Rahul", "Amit",
        "Sneha", "Neha", "Rohan", "Pooja", "Kiran",
        "Anjali", "Om", "Riya", "Arjun", "Meena"
    ],
    "Age": [
        22, 21, 23, 22, 24, 21, 22, 23, 21, 25,
        22, 24, 21, 23, 22
    ],
    "Study_Hours": [
        5, 7, 6, 2, 3, 8, 5, 2, 7, 1,
        6, 3, 8, 4, 5
    ],
    "Attendance": [
        85, 90, 80, 60, 70, 95, 88, 55, 92, 50,
        86, 65, 96, 75, 82
    ],
    "Department": [
        "AI&DS", "Computer", "AI&DS", "Computer",
        "AI&DS", "Computer", "AI&DS", "Computer",
        "AI&DS", "Computer", "AI&DS", "Computer",
        "AI&DS", "Computer", "AI&DS"
    ],
    "Admission_Date": [
        "2023-07-01", "2023-07-05", "2023-07-10",
        "2023-07-12", "2023-07-15", "2023-07-18",
        "2023-07-20", "2023-07-22", "2023-07-25",
        "2023-07-28", "2023-08-01", "2023-08-05",
        "2023-08-08", "2023-08-10", "2023-08-12"
    ],
    "Marks": [
        85, 90, 78, 45, 60, 95, 88, 50, 92, 40,
        82, 55, 96, 72, 84
    ]
})

print("\nSample Dataset:")
print(df)


# ============================================================
# TOPIC 56: DATASET PREPARATION
# ============================================================

print("\n" + "=" * 70)
print("TOPIC 56: DATASET PREPARATION")
print("=" * 70)

# 1. Feature and Target Separation

print("\n1. Feature and Target Separation:")

X = df.drop(columns=["Marks"])
y = df["Marks"]

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(y.head())

print("\nFeature Shape:", X.shape)
print("Target Shape:", y.shape)


# 2. Joins

print("\n2. Dataset Joins:")

department_info = pd.DataFrame({
    "Department": ["AI&DS", "Computer"],
    "Department_Code": [101, 102]
})

merged_df = df.merge(
    department_info,
    on="Department",
    how="left"
)

print(merged_df[
    ["Student", "Department", "Department_Code"]
].head())


# 3. Clean Schema

print("\n3. Clean Schema:")

print("Column Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())


# ============================================================
# TOPIC 57: FEATURE ENGINEERING
# ============================================================

print("\n" + "=" * 70)
print("TOPIC 57: FEATURE ENGINEERING")
print("=" * 70)

# 1. Derived Features

print("\n1. Derived Features:")

feature_df = df.copy()

feature_df["Study_Category"] = np.where(
    feature_df["Study_Hours"] >= 5,
    "High Study",
    "Low Study"
)

feature_df["Attendance_Percentage"] = (
    feature_df["Attendance"] / 100
) * 100

print(feature_df[
    ["Student", "Study_Hours", "Study_Category",
     "Attendance_Percentage"]
].head())


# 2. Categorical Encoding

print("\n2. Categorical Encoding:")

encoded_df = pd.get_dummies(
    feature_df,
    columns=["Department"],
    dtype=int
)

print(encoded_df.head())

print("\nEncoded Columns:")
print(encoded_df.columns.tolist())


# 3. Datetime Features

print("\n3. Datetime Features:")

feature_df["Admission_Date"] = pd.to_datetime(
    feature_df["Admission_Date"]
)

feature_df["Admission_Year"] = (
    feature_df["Admission_Date"].dt.year
)

feature_df["Admission_Month"] = (
    feature_df["Admission_Date"].dt.month
)

feature_df["Admission_Day"] = (
    feature_df["Admission_Date"].dt.day
)

print(feature_df[
    ["Student", "Admission_Date", "Admission_Year",
     "Admission_Month", "Admission_Day"]
].head())


# ============================================================
# TOPIC 58: MISSING DATA STRATEGY
# ============================================================

print("\n" + "=" * 70)
print("TOPIC 58: MISSING DATA STRATEGY")
print("=" * 70)

# Creating Missing Values

missing_df = df.copy()

missing_df.loc[0, "Study_Hours"] = np.nan
missing_df.loc[3, "Attendance"] = np.nan
missing_df.loc[5, "Department"] = np.nan

print("\nDataset With Missing Values:")
print(missing_df.head(7))

print("\nMissing Values Count:")
print(missing_df.isnull().sum())


# 1. Imputation Concepts

print("\n1. Imputation Concepts:")

print("""
Mean Imputation:
Missing numerical values are replaced by mean.

Median Imputation:
Missing numerical values are replaced by median.

Mode Imputation:
Missing categorical values are replaced by mode.
""")


# 2. Training-only Fitted Statistics

print("\n2. Training-only Fitted Statistics:")

sample_values = pd.Series([10, 20, 30, np.nan, 50])

print("Original Values:")
print(sample_values)

training_mean = sample_values.mean()

filled_values = sample_values.fillna(training_mean)

print("\nTraining Mean:", training_mean)

print("\nAfter Imputation:")
print(filled_values)


# ============================================================
# TOPIC 59: DATA LEAKAGE PREVENTION
# ============================================================

print("\n" + "=" * 70)
print("TOPIC 59: DATA LEAKAGE PREVENTION")
print("=" * 70)

# 1. Train/Test Split Before Fitting Preprocessing

print("\n1. Train/Test Split:")

ml_df = df.copy()

ml_df["Admission_Date"] = pd.to_datetime(
    ml_df["Admission_Date"]
)

ml_df["Admission_Year"] = (
    ml_df["Admission_Date"].dt.year
)

ml_df["Admission_Month"] = (
    ml_df["Admission_Date"].dt.month
)

ml_df = ml_df.drop(columns=["Student", "Admission_Date"])

X = ml_df.drop(columns=["Marks"])
y = ml_df["Marks"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)

print("\nTraining Target Shape:", y_train.shape)
print("Testing Target Shape:", y_test.shape)


# 2. Preventing Data Leakage

print("\n2. Data Leakage Prevention:")

print("""
Important Rules:

1. Split data into training and testing sets first.
2. Fit preprocessing only on training data.
3. Transform training data using training statistics.
4. Transform testing data using the same fitted transformer.
5. Never calculate preprocessing statistics using test data.
""")


# ============================================================
# TOPIC 60: MODEL-READY DATA
# ============================================================

print("\n" + "=" * 70)
print("TOPIC 60: MODEL-READY DATA")
print("=" * 70)

# 1. to_numpy()

print("\n1. Converting Pandas DataFrame to NumPy:")

sample_array = df[["Age", "Study_Hours", "Attendance"]].to_numpy()

print(sample_array[:5])

print("\nArray Shape:", sample_array.shape)


# 2. Scikit-learn Integration

print("\n2. Scikit-learn Integration:")

numeric_features = [
    "Age",
    "Study_Hours",
    "Attendance",
    "Admission_Year",
    "Admission_Month"
]

categorical_features = ["Department"]


# 3. Preprocessing Pipelines

print("\n3. Preprocessing Pipelines:")

numeric_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(
    transformers=[
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features)
    ]
)

# Complete Machine Learning Pipeline

model_pipeline = Pipeline(steps=[
    ("preprocessing", preprocessor),
    ("model", RandomForestRegressor(
        n_estimators=100,
        random_state=42
    ))
])


# 4. Model Training

print("\n4. Model Training:")

model_pipeline.fit(X_train, y_train)

print("Model Trained Successfully!")


# 5. Model Prediction

print("\n5. Model Prediction:")

predictions = model_pipeline.predict(X_test)

print("Actual Marks:")
print(y_test.to_numpy())

print("\nPredicted Marks:")
print(np.round(predictions, 2))


# 6. Model Evaluation

print("\n6. Model Evaluation:")

mae = mean_absolute_error(y_test, predictions)

r2 = r2_score(y_test, predictions)

print("Mean Absolute Error:", round(mae, 2))
print("R2 Score:", round(r2, 2))


# ============================================================
# FINAL SUMMARY
# ============================================================

print("\n" + "=" * 70)
print("MODULE 12 COMPLETED SUCCESSFULLY!")
print("=" * 70)

print("""
Topics Completed:

56. Dataset Preparation
57. Feature Engineering
58. Missing Data Strategy
59. Data Leakage Prevention
60. Model-Ready Data

Pandas Training: All 12 Modules Completed!

Thank You!
""")