import pandas as pd
import numpy as np
import os

print("=" * 65)
print("MODULE 11: PERFORMANCE AND BEST PRACTICES")
print("=" * 65)

# Sample Dataset
df = pd.DataFrame({
    "Student": ["Sakshi", "Priya", "Aakanksha", "Rahul", "Amit",
                "Sneha", "Neha", "Rohan", "Pooja", "Kiran"],
    "Age": [22, 21, 23, 22, 24, 21, 22, 23, 21, 25],
    "Marks": [85, 90, 78, 45, 60, 95, 88, 50, 92, 40],
    "Department": ["AI&DS", "Computer", "AI&DS", "Computer",
                   "AI&DS", "Computer", "AI&DS", "Computer",
                   "AI&DS", "Computer"]
})

print("\nSample Dataset:")
print(df)


# ============================================================
# TOPIC 51: DATA TYPES AND MEMORY
# ============================================================

print("\n" + "=" * 65)
print("TOPIC 51: DATA TYPES AND MEMORY")
print("=" * 65)

# 1. Memory Usage
print("\n1. Memory Usage:")
print(df.memory_usage(deep=True))

print("\nTotal Memory Usage:")
print(df.memory_usage(deep=True).sum(), "bytes")

# 2. Categorical Data Types
print("\n2. Categorical Data Types:")

df["Department"] = df["Department"].astype("category")

print("Department Data Type:")
print(df["Department"].dtype)

print("\nCategories:")
print(df["Department"].cat.categories)

# 3. Nullable Data Types
print("\n3. Nullable Data Types:")

df["Marks"] = df["Marks"].astype("Int64")

df.loc[0, "Marks"] = pd.NA

print(df[["Student", "Marks"]])
print("\nMarks Data Type:")
print(df["Marks"].dtype)

print("\nMemory After Data Type Optimization:")
print(df.memory_usage(deep=True))


# ============================================================
# TOPIC 52: EFFICIENT OPERATIONS
# ============================================================

print("\n" + "=" * 65)
print("TOPIC 52: EFFICIENT OPERATIONS")
print("=" * 65)

# 1. Vectorization
print("\n1. Vectorization:")

df["Bonus_Marks"] = df["Marks"] + 5

print(df[["Student", "Marks", "Bonus_Marks"]])

# 2. Avoiding Row-wise Iteration
print("\n2. Avoiding Row-wise Iteration:")

# Efficient vectorized operation
df["Result"] = np.where(
    df["Marks"].isna(),
    "Not Available",
    np.where(df["Marks"].ge(40).fillna(False), "Pass", "Fail")
)
print(df[["Student", "Marks", "Result"]])

# Vectorized comparison
print("\nStudents Scoring Above 80:")
print(df[df["Marks"] > 80])


# ============================================================
# TOPIC 53: COPY AND ASSIGNMENT
# ============================================================

print("\n" + "=" * 65)
print("TOPIC 53: COPY AND ASSIGNMENT")
print("=" * 65)

# 1. Explicit Copies
print("\n1. Explicit Copies:")

df_copy = df.copy()

df_copy["Age"] = df_copy["Age"] + 1

print("Original DataFrame:")
print(df[["Student", "Age"]])

print("\nCopied DataFrame:")
print(df_copy[["Student", "Age"]])

# 2. LOC Assignment
print("\n2. LOC Assignment:")

df.loc[df["Marks"] >= 80, "Grade"] = "A"
df.loc[df["Marks"] < 80, "Grade"] = "B"

print(df[["Student", "Marks", "Grade"]])

# 3. Avoiding Chained Assignment
print("\n3. Avoiding Chained Assignment:")

# Correct method using loc
df.loc[df["Marks"] < 50, "Performance"] = "Needs Improvement"
df.loc[df["Marks"] >= 50, "Performance"] = "Good"

print(df[["Student", "Marks", "Performance"]])


# ============================================================
# TOPIC 54: LARGE FILES
# ============================================================

print("\n" + "=" * 65)
print("TOPIC 54: LARGE FILES")
print("=" * 65)

# Create sample CSV file
print("\nCreating Sample CSV File:")

large_df = pd.concat([df] * 100, ignore_index=True)

large_df.to_csv("large_students.csv", index=False)

print("Large CSV File Created Successfully!")

# 1. Reading Files Using Chunksize
print("\n1. Reading Files Using Chunksize:")

total_rows = 0

for chunk in pd.read_csv("large_students.csv", chunksize=100):
    total_rows += len(chunk)

print("Total Rows Processed:", total_rows)

# 2. Selective Columns
print("\n2. Selective Columns:")

selected_df = pd.read_csv(
    "large_students.csv",
    usecols=["Student", "Marks", "Department"]
)

print(selected_df.head())

# 3. Efficient File Formats
print("\n3. Efficient File Formats:")

# CSV Format
large_df.to_csv("students_module11.csv", index=False)

# Pickle Format
large_df.to_pickle("students_module11.pkl")

print("CSV File Saved Successfully!")
print("Pickle File Saved Successfully!")

# Read Pickle File
pickle_df = pd.read_pickle("students_module11.pkl")

print("\nPickle Data:")
print(pickle_df.head())


# ============================================================
# TOPIC 55: REPRODUCIBILITY
# ============================================================

print("\n" + "=" * 65)
print("TOPIC 55: REPRODUCIBILITY")
print("=" * 65)

# 1. Deterministic Sorting
print("\n1. Deterministic Sorting:")

sorted_df = df.sort_values(
    by=["Department", "Marks"],
    ascending=[True, False],
    na_position="last"
)

print(sorted_df[["Student", "Department", "Marks"]])

# 2. Consistent Transformations
print("\n2. Consistent Transformations:")

def calculate_grade(marks):
    if pd.isna(marks):
        return "Not Available"
    elif marks >= 80:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "Fail"


df["Final_Grade"] = df["Marks"].apply(calculate_grade)

print(df[["Student", "Marks", "Final_Grade"]])

# 3. Reproducible Random Data
print("\n3. Reproducible Random Data:")

np.random.seed(42)

random_values = np.random.randint(1, 100, size=5)

print("Random Values:")
print(random_values)

# 4. Validation Checks
print("\n4. Validation Checks:")

print("Dataset Shape:", df.shape)

print("Duplicate Rows:", df.duplicated().sum())

print("Missing Values:")
print(df.isnull().sum())

print("Data Types:")
print(df.dtypes)

print("\nMarks Validation:")
print("Minimum Marks:", df["Marks"].min())
print("Maximum Marks:", df["Marks"].max())


# ============================================================
# FINAL SUMMARY
# ============================================================

print("\n" + "=" * 65)
print("MODULE 11 COMPLETED SUCCESSFULLY!")
print("=" * 65)

print("""
Topics Completed:

51. Data Types and Memory
52. Efficient Operations
53. Copy and Assignment
54. Large Files
55. Reproducibility

Thank You!
""")
