# ============================================================
# MODULE 10: EXPLORATORY DATA ANALYSIS
# Topics 46 to 50
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# Create folder for saving plots
os.makedirs("module_10_plots", exist_ok=True)

print("=" * 65)
print("MODULE 10: EXPLORATORY DATA ANALYSIS")
print("=" * 65)

# ------------------------------------------------------------
# SAMPLE DATASET
# ------------------------------------------------------------

data = {
    "Student": [
        "Sakshi", "Priya", "Aakanksha", "Rahul",
        "Amit", "Sneha", "Neha", "Rohan",
        "Pooja", "Kiran", "Anjali", "Om"
    ],
    "Age": [22, 21, 23, 22, 24, 21, 22, 23, 21, 25, 22, 24],
    "Marks": [85, 90, np.nan, 45, 60, 95, 78, 50, 92, 40, 82, 55],
    "Study_Hours": [5, 7, 6, 2, 3, 8, 5, 2, np.nan, 1, 6, 3],
    "Department": [
        "AI&DS", "Computer", "AI&DS", "Computer",
        "AI&DS", "Computer", "AI&DS", "Computer",
        "AI&DS", "Computer", "AI&DS", "Computer"
    ],
    "Result": [
        "Pass", "Pass", "Pass", "Fail",
        "Pass", "Pass", "Pass", "Fail",
        "Pass", "Fail", "Pass", "Fail"
    ]
}

df = pd.DataFrame(data)

print("\nSample Dataset:")
print(df)

# ------------------------------------------------------------
# TOPIC 46: DATASET PROFILING
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("TOPIC 46: DATASET PROFILING")
print("=" * 65)

# 1. Shape
print("\n1. Shape")
print("Rows and Columns:", df.shape)
print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])

# 2. Schema
print("\n2. Schema")
print("\nDataset Information:")
df.info()

print("\nColumn Data Types:")
print(df.dtypes)

# 3. Missingness
print("\n3. Missingness")
print("\nMissing Values:")
print(df.isnull().sum())

print("\nMissing Value Percentage:")
print((df.isnull().mean() * 100).round(2))

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

# Handle missing numerical values using median
df["Marks"] = df["Marks"].fillna(df["Marks"].median())
df["Study_Hours"] = df["Study_Hours"].fillna(
    df["Study_Hours"].median()
)

print("\nAfter Handling Missing Values:")
print(df.isnull().sum())

# 4. Basic Distributions
print("\n4. Basic Distributions")

print("\nNumerical Summary:")
print(df.describe())

print("\nCategorical Summary:")
print(df.describe(include="str"))

# ------------------------------------------------------------
# TOPIC 47: UNIVARIATE ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("TOPIC 47: UNIVARIATE ANALYSIS")
print("=" * 65)

# 1. Frequency
print("\n1. Frequency")

print("\nDepartment Frequency:")
print(df["Department"].value_counts())

print("\nResult Frequency:")
print(df["Result"].value_counts())

# 2. Spread
print("\n2. Spread")

print("Minimum Marks:", df["Marks"].min())
print("Maximum Marks:", df["Marks"].max())
print("Mean Marks:", df["Marks"].mean())
print("Median Marks:", df["Marks"].median())
print("Standard Deviation:", df["Marks"].std())
print("Variance:", df["Marks"].var())
print("Range:", df["Marks"].max() - df["Marks"].min())

# 3. Skewness
print("\n3. Skewness")

print("Marks Skewness:")
print(df["Marks"].skew())

print("\nStudy Hours Skewness:")
print(df["Study_Hours"].skew())

# 4. Outliers using IQR
print("\n4. Outliers")

Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

outliers = df[
    (df["Marks"] < lower_limit) |
    (df["Marks"] > upper_limit)
]

print("\nDetected Outliers:")
print(outliers[["Student", "Marks"]])

# ------------------------------------------------------------
# TOPIC 48: BIVARIATE ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("TOPIC 48: BIVARIATE ANALYSIS")
print("=" * 65)

# 1. Scatter Analysis
print("\n1. Scatter Analysis")

print("\nStudy Hours and Marks:")
print(df[["Study_Hours", "Marks"]])

plt.figure(figsize=(7, 5))
plt.scatter(df["Study_Hours"], df["Marks"])
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.grid(True)
plt.tight_layout()
plt.savefig("module_10_plots/scatter_plot.png")
plt.close()

print("Scatter Plot saved.")

# 2. Correlation
print("\n2. Correlation")

correlation = df[["Age", "Marks", "Study_Hours"]].corr()

print("\nCorrelation Matrix:")
print(correlation)

# 3. Cross Tabulation
print("\n3. Cross Tabulation")

cross_table = pd.crosstab(
    df["Department"],
    df["Result"]
)

print("\nDepartment vs Result:")
print(cross_table)

# ------------------------------------------------------------
# TOPIC 49: VISUALIZATION
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("TOPIC 49: VISUALIZATION")
print("=" * 65)

# 1. DataFrame Plot
print("\n1. DataFrame Plot")

df.plot(
    x="Student",
    y="Marks",
    kind="bar",
    figsize=(9, 5),
    title="Student Marks"
)

plt.ylabel("Marks")
plt.tight_layout()
plt.savefig("module_10_plots/dataframe_plot.png")
plt.close()

print("DataFrame Plot saved.")

# 2. Histogram
print("\n2. Histogram")

plt.figure(figsize=(7, 5))
df["Marks"].hist(bins=5)
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.title("Marks Distribution")
plt.tight_layout()
plt.savefig("module_10_plots/histogram.png")
plt.close()

print("Histogram saved.")

# 3. Boxplot
print("\n3. Boxplot")

plt.figure(figsize=(7, 5))
df.boxplot(column="Marks")
plt.title("Marks Boxplot")
plt.ylabel("Marks")
plt.tight_layout()
plt.savefig("module_10_plots/boxplot.png")
plt.close()

print("Boxplot saved.")

# 4. Matplotlib Integration
print("\n4. Matplotlib Integration")

plt.figure(figsize=(7, 5))
plt.plot(
    df["Student"],
    df["Marks"],
    marker="o"
)
plt.xlabel("Student")
plt.ylabel("Marks")
plt.title("Student Performance")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("module_10_plots/matplotlib_plot.png")
plt.close()

print("Matplotlib Plot saved.")

# ------------------------------------------------------------
# TOPIC 50: FEATURE RELATIONSHIPS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("TOPIC 50: FEATURE RELATIONSHIPS")
print("=" * 65)

# 1. Target Distribution
print("\n1. Target Distribution")

target_distribution = df["Result"].value_counts()

print(target_distribution)

# 2. Class Imbalance
print("\n2. Class Imbalance")

class_percentage = (
    df["Result"].value_counts(normalize=True) * 100
)

print("\nClass Percentage:")
print(class_percentage.round(2))

if class_percentage.max() > 80:
    print("Dataset may have class imbalance.")
else:
    print("No severe class imbalance detected.")

# Target Distribution Plot
plt.figure(figsize=(7, 5))
target_distribution.plot(kind="bar")
plt.xlabel("Result")
plt.ylabel("Count")
plt.title("Pass and Fail Distribution")
plt.tight_layout()
plt.savefig("module_10_plots/target_distribution.png")
plt.close()

print("Target Distribution Plot saved.")

# 3. Category Comparisons
print("\n3. Category Comparisons")

department_comparison = df.groupby("Department")[
    ["Marks", "Study_Hours"]
].mean()

print("\nDepartment-wise Average:")
print(department_comparison)

department_comparison.plot(
    kind="bar",
    figsize=(8, 5),
    title="Department-wise Average Comparison"
)

plt.ylabel("Average")
plt.tight_layout()
plt.savefig("module_10_plots/category_comparison.png")
plt.close()

print("Category Comparison Plot saved.")

# ------------------------------------------------------------
# FINAL SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("MODULE 10 COMPLETED SUCCESSFULLY!")
print("=" * 65)

print("\nTopics Completed:")
print("46. Dataset Profiling")
print("47. Univariate Analysis")
print("48. Bivariate Analysis")
print("49. Visualization")
print("50. Feature Relationships")

print("\nAll plots are saved in the module_10_plots folder.")

print("\nThank You!")