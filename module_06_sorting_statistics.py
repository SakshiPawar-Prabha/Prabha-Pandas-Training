import pandas as pd
import numpy as np

# Create DataFrame
data = {
    "Name": ["Sakshi", "Priya", "Rahul", "Aakanksha", "Rohit", "Neha"],
    "Age": [22, 21, 23, 22, 24, 21],
    "Marks": [85, 90, 78, 88, 95, 80],
    "City": ["Jalna", "Pune", "Mumbai", "Jalna", "Pune", "Mumbai"],
    "Department": ["AI", "CS", "AI", "CS", "AI", "CS"]
}

df = pd.DataFrame(data)

print("\nOriginal DataFrame:")
print(df)


# ==================================================
# Topic 26: Sorting
# ==================================================

print("\n========== Topic 26: Sorting ==========")

# 1. sort_values()
print("\n1. Sorting by Marks:")
print(df.sort_values(by="Marks"))

# 2. sort_index()
print("\n2. Sorting by Index:")
print(df.sort_index(ascending=False))

# 3. ascending
print("\n3. Ascending and Descending:")
print("Ascending:")
print(df.sort_values(by="Age", ascending=True))

print("\nDescending:")
print(df.sort_values(by="Age", ascending=False))

# 4. na_position
missing_df = pd.DataFrame({
    "Name": ["Sakshi", "Priya", "Rahul", "Neha"],
    "Marks": [85, np.nan, 78, 90]
})

print("\n4. NA Position - Last:")
print(missing_df.sort_values(
    by="Marks",
    na_position="last"
))

print("\nNA Position - First:")
print(missing_df.sort_values(
    by="Marks",
    na_position="first"
))


# ==================================================
# Topic 27: Summary Statistics
# ==================================================

print("\n========== Topic 27: Summary Statistics ==========")

# 1. describe()
print("\n1. Describe:")
print(df.describe())

# 2. mean()
print("\n2. Mean:")
print(df["Marks"].mean())

# 3. median()
print("\n3. Median:")
print(df["Marks"].median())

# 4. mode()
print("\n4. Mode:")
print(df["Marks"].mode())

# 5. std()
print("\n5. Standard Deviation:")
print(df["Marks"].std())

# 6. quantile()
print("\n6. Quantile:")
print("25%:", df["Marks"].quantile(0.25))
print("50%:", df["Marks"].quantile(0.50))
print("75%:", df["Marks"].quantile(0.75))


# ==================================================
# Topic 28: Frequency Analysis
# ==================================================

print("\n========== Topic 28: Frequency Analysis ==========")

# 1. value_counts()
print("\n1. Value Counts:")
print(df["City"].value_counts())

# 2. unique()
print("\n2. Unique Values:")
print(df["City"].unique())

# 3. nunique()
print("\n3. Number of Unique Values:")
print(df["City"].nunique())


# ==================================================
# Topic 29: Correlation Analysis
# ==================================================

print("\n========== Topic 29: Correlation Analysis ==========")

# Select Numeric Columns
numeric_df = df.select_dtypes(include="number")

print("\nNumeric Columns:")
print(numeric_df)

# 1. corr()
print("\n1. Correlation:")
print(numeric_df.corr())

# 2. cov()
print("\n2. Covariance:")
print(numeric_df.cov())


# ==================================================
# Topic 30: Outlier Inspection
# ==================================================

print("\n========== Topic 30: Outlier Inspection ==========")

outlier_data = pd.DataFrame({
    "Marks": [45, 50, 55, 60, 65, 70, 75, 80, 85, 200]
})

print("\nOriginal Marks:")
print(outlier_data)

# 1. IQR Method
Q1 = outlier_data["Marks"].quantile(0.25)
Q3 = outlier_data["Marks"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

print("\n1. IQR Method:")
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

outliers = outlier_data[
    (outlier_data["Marks"] < lower_limit) |
    (outlier_data["Marks"] > upper_limit)
]

print("\nOutliers:")
print(outliers)


# 2. Percentile Thresholds
lower_percentile = outlier_data["Marks"].quantile(0.05)
upper_percentile = outlier_data["Marks"].quantile(0.95)

print("\n2. Percentile Thresholds:")
print("5th Percentile:", lower_percentile)
print("95th Percentile:", upper_percentile)

percentile_outliers = outlier_data[
    (outlier_data["Marks"] < lower_percentile) |
    (outlier_data["Marks"] > upper_percentile)
]

print("\nPercentile Outliers:")
print(percentile_outliers)


# 3. Z-Score Method
mean = outlier_data["Marks"].mean()
std = outlier_data["Marks"].std()

outlier_data["Z_Score"] = (
    outlier_data["Marks"] - mean
) / std

print("\n3. Z-Score:")
print(outlier_data)

z_score_outliers = outlier_data[
    outlier_data["Z_Score"].abs() > 2
]

print("\nZ-Score Outliers:")
print(z_score_outliers)