import pandas as pd
import time

# Create DataFrame
data = {
    "Name": ["Sakshi", "Priya", "Rahul", "Aakanksha"],
    "Age": [22, 21, 23, 22],
    "Marks": [85, 90, 78, 88],
    "City": ["Jalna", "Pune", "Mumbai", "Nashik"]
}

df = pd.DataFrame(data)

print("\nOriginal DataFrame:")
print(df)


# ==================================================
# Topic 21: Create and Modify Columns
# ==================================================

print("\n========== Topic 21: Create and Modify ==========")

# 1. Direct Assignment
df["Grade"] = ["A", "A+", "B", "A"]

print("\n1. Direct Assignment:")
print(df)

# 2. assign()
df = df.assign(Bonus=df["Marks"] + 5)

print("\n2. Using assign():")
print(df)

# 3. rename()
df = df.rename(columns={"Marks": "Percentage"})

print("\n3. Using rename():")
print(df)

# 4. drop()
df = df.drop(columns=["Bonus"])

print("\n4. Using drop():")
print(df)


# ==================================================
# Topic 22: Arithmetic Operations
# ==================================================

print("\n========== Topic 22: Arithmetic Operations ==========")

# 1. Vectorized Calculations
df["Total"] = df["Percentage"] + 5
df["Half_Marks"] = df["Percentage"] / 2
df["Double_Marks"] = df["Percentage"] * 2

print("\n1. Vectorized Calculations:")
print(df[["Name", "Percentage", "Total",
          "Half_Marks", "Double_Marks"]])

# 2. Alignment
series1 = pd.Series(
    [10, 20, 30],
    index=["A", "B", "C"]
)

series2 = pd.Series(
    [5, 15, 25],
    index=["B", "C", "D"]
)

alignment_result = series1 + series2

print("\n2. Series Alignment:")
print("Series 1:")
print(series1)

print("\nSeries 2:")
print(series2)

print("\nAfter Addition:")
print(alignment_result)

# 3. Conditional Columns
df["Result"] = df["Percentage"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

print("\n3. Conditional Columns:")
print(df[["Name", "Percentage", "Result"]])


# ==================================================
# Topic 23: Mapping and Applying
# ==================================================

print("\n========== Topic 23: Mapping and Applying ==========")

# 1. map()
grade_mapping = {
    "A": "Excellent",
    "A+": "Outstanding",
    "B": "Good"
}

df["Grade_Description"] = df["Grade"].map(grade_mapping)

print("\n1. Using map():")
print(df[["Name", "Grade", "Grade_Description"]])

# 2. apply()
df["Marks_Status"] = df["Percentage"].apply(
    lambda x: "High" if x >= 85 else "Average"
)

print("\n2. Using apply():")
print(df[["Name", "Percentage", "Marks_Status"]])

# 3. Vectorization vs Python Functions

numbers = pd.Series(range(1, 100001))

# Vectorized operation
start = time.time()

vectorized_result = numbers * 2

vectorized_time = time.time() - start

# Python function operation
start = time.time()

python_result = [x * 2 for x in numbers]

python_time = time.time() - start

print("\n3. Vectorization vs Python Functions:")

print("Vectorized Time:", vectorized_time)
print("Python Function Time:", python_time)

print("Vectorized Result:")
print(vectorized_result.head())


# ==================================================
# Topic 24: Text Processing
# ==================================================

print("\n========== Topic 24: Text Processing ==========")

text_data = {
    "Name": [" sakshi ", "PRIYA", "Rahul ", " aakanksha "],
    "City": [" jalna ", "PUNE", "mumbai", " NASHIK "]
}

text_df = pd.DataFrame(text_data)

print("\nOriginal Text Data:")
print(text_df)

# 1. str.strip()
text_df["Name"] = text_df["Name"].str.strip()

# 2. str.lower()
text_df["Name_Lower"] = text_df["Name"].str.lower()

# 3. str.replace()
text_df["City"] = text_df["City"].str.strip().str.lower()

text_df["City"] = text_df["City"].str.replace(
    "pune", "pune city"
)

# 4. str.contains()
text_df["Contains_A"] = text_df["Name"].str.contains(
    "a", case=False
)

# 5. str.split()
text_df["First_Name"] = text_df["Name"].str.split().str[0]

print("\nAfter Text Processing:")
print(text_df)


# ==================================================
# Topic 25: Value Replacement
# ==================================================

print("\n========== Topic 25: Value Replacement ==========")

replace_data = {
    "Name": ["Sakshi", "Priya", "Rahul", "Aakanksha"],
    "Marks": [85, 0, 78, 105]
}

replace_df = pd.DataFrame(replace_data)

print("\nOriginal Data:")
print(replace_df)

# 1. replace()
replace_df["Marks"] = replace_df["Marks"].replace(0, 50)

print("\n1. Using replace():")
print(replace_df)

# 2. where()
replace_df["Status"] = replace_df["Marks"].where(
    replace_df["Marks"] >= 40,
    "Fail"
)

print("\n2. Using where():")
print(replace_df)

# 3. mask()
replace_df["Updated_Marks"] = replace_df["Marks"].mask(
    replace_df["Marks"] > 100,
    100
)

print("\n3. Using mask():")
print(replace_df)

# 4. clip()
replace_df["Clipped_Marks"] = replace_df["Marks"].clip(
    lower=0,
    upper=100
)

print("\n4. Using clip():")
print(replace_df)


# ==================================================
# Module 05 Completed
# ==================================================

print("\n==============================================")
print("MODULE 05 COMPLETED SUCCESSFULLY")
print("==============================================")