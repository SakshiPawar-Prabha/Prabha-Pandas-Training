import pandas as pd

# Sample DataFrame
data = {
    "Name": ["Sakshi", "Aakanksha", "Rahul", "Priya", "Sakshi"],
    "Age": [22, None, 23, 22, 22],
    "Marks": [85, 90, None, 88, 85],
    "City": ["Jalna", "Pune", None, "Nashik", "Jalna"]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)


# =====================================
# Topic 16: Missing Value Detection
# =====================================

# 1. Using isna()
print("\n--- Using isna() ---")
print(df.isna())

# 2. Using notna()
print("\n--- Using notna() ---")
print(df.notna())

# 3. Missing Value Counts
print("\n--- Missing Value Counts ---")
print(df.isna().sum())


# =====================================
# Topic 17: Missing Value Treatment
# =====================================

# 1. Using dropna()
print("\n--- Using dropna() ---")
print(df.dropna())

# 2. Using fillna()
print("\n--- Using fillna() ---")
print(df.fillna({
    "Age": 22,
    "Marks": 80,
    "City": "Unknown"
}))

# 3. Using ffill()
print("\n--- Using ffill() ---")
print(df.ffill())

# 4. Using bfill()
print("\n--- Using bfill() ---")
print(df.bfill())


# =====================================
# Topic 18: Duplicate Handling
# =====================================

# Sample DataFrame with duplicates
duplicate_data = {
    "Name": ["Sakshi", "Rahul", "Priya", "Sakshi"],
    "Age": [22, 23, 21, 22],
    "City": ["Jalna", "Mumbai", "Pune", "Jalna"]
}

df_duplicate = pd.DataFrame(duplicate_data)

print("\nOriginal Duplicate Data:")
print(df_duplicate)

# 1. Using duplicated()
print("\n--- Using duplicated() ---")
print(df_duplicate.duplicated())

# 2. Using drop_duplicates()
print("\n--- Using drop_duplicates() ---")
print(df_duplicate.drop_duplicates())

# 3. Using subset
print("\n--- Using subset ---")
print(df_duplicate.drop_duplicates(subset=["Name"]))


# =====================================
# Topic 19: Data Type Conversion
# =====================================

conversion_data = {
    "Name": ["Sakshi", "Rahul", "Priya"],
    "Age": ["22", "23", "21"],
    "Marks": ["85", "90", "88"],
    "Date": ["2026-12-20", "2026-12-21", "2026-12-22"]
}

df_conversion = pd.DataFrame(conversion_data)

print("\nOriginal Data Types:")
print(df_conversion.dtypes)

# 1. Using astype()
print("\n--- Using astype() ---")
df_conversion["Age"] = df_conversion["Age"].astype(int)
print(df_conversion.dtypes)

# 2. Using to_numeric()
print("\n--- Using to_numeric() ---")
df_conversion["Marks"] = pd.to_numeric(df_conversion["Marks"])
print(df_conversion.dtypes)

# 3. Using to_datetime()
print("\n--- Using to_datetime() ---")
df_conversion["Date"] = pd.to_datetime(df_conversion["Date"])
print(df_conversion)
print(df_conversion.dtypes)



# Topic 20: Data Quality
# =====================================

quality_data = {
    "Name": ["Sakshi", "Rahul", "Priya", "Aakanksha"],
    "Age": [22, 23, 21, 25],
    "Marks": [85, 105, 88, -5],
    "City": [" jalna ", "MUMBAI", "pune", "NASHIK"]
}

df_quality = pd.DataFrame(quality_data)

print("\nOriginal Data Quality Data:")
print(df_quality)

# 1. Inconsistent Values
print("\n--- Inconsistent Values ---")
df_quality["City"] = df_quality["City"].str.strip().str.title()
print(df_quality)

# 2. Range Checks
print("\n--- Range Checks ---")

# Age should be between 18 and 60
valid_age = df_quality["Age"].between(18, 60)

# Marks should be between 0 and 100
valid_marks = df_quality["Marks"].between(0, 100)

print("Valid Age:")
print(valid_age)

print("Valid Marks:")
print(valid_marks)

# 3. Validation Rules
print("\n--- Validation Rules ---")

df_quality["Age_Valid"] = valid_age
df_quality["Marks_Valid"] = valid_marks

df_quality["Data_Valid"] = valid_age & valid_marks

print(df_quality)

print("\n--- Final Valid Records ---")
print(df_quality[df_quality["Data_Valid"] == True])

print("\n--- Final Invalid Records ---")
print(df_quality[df_quality["Data_Valid"] == False])