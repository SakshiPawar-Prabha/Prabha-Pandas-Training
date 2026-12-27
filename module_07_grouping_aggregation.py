import pandas as pd
import numpy as np

# Create DataFrame
data = {
    "Name": ["Sakshi", "Priya", "Aakanksha", "Rahul", "Amit",
             "Sneha", "Pooja", "Rohan"],
    "City": ["Jalna", "Pune", "Jalna", "Mumbai", "Pune",
             "Mumbai", "Jalna", "Pune"],
    "Department": ["AI", "CS", "AI", "CS", "AI",
                   "CS", "CS", "AI"],
    "Marks": [85, 90, 88, 75, 80, 95, 70, 92],
    "Age": [22, 21, 23, 22, 21, 22, 23, 21]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)


# ==================================================
# TOPIC 31: GROUPBY OPERATIONS
# ==================================================

print("\n========== TOPIC 31: GROUPBY OPERATIONS ==========")

# 1. GroupBy using single key
print("\nGroup by City:")
city_group = df.groupby("City")
print(city_group["Marks"].mean())

# 2. GroupBy using multiple keys
print("\nGroup by City and Department:")
multi_group = df.groupby(["City", "Department"])
print(multi_group["Marks"].mean())


# ==================================================
# TOPIC 32: AGGREGATION
# ==================================================

print("\n========== TOPIC 32: AGGREGATION ==========")

# 1. Sum
print("\nTotal Marks by City:")
print(df.groupby("City")["Marks"].sum())

# 2. Count
print("\nCount of Marks by City:")
print(df.groupby("City")["Marks"].count())

# 3. Size
print("\nNumber of Rows by City:")
print(df.groupby("City").size())

# 4. Mean
print("\nAverage Marks by City:")
print(df.groupby("City")["Marks"].mean())

# 5. Agg - Multiple Aggregations
print("\nMultiple Aggregations:")
print(
    df.groupby("City")["Marks"].agg(
        ["sum", "count", "mean", "min", "max"]
    )
)

# 6. Named Aggregations
print("\nNamed Aggregations:")
result = df.groupby("City").agg(
    Total_Marks=("Marks", "sum"),
    Average_Marks=("Marks", "mean"),
    Maximum_Marks=("Marks", "max"),
    Student_Count=("Name", "count")
)
print(result)


# ==================================================
# TOPIC 33: GROUP TRANSFORMATION
# ==================================================

print("\n========== TOPIC 33: GROUP TRANSFORMATION ==========")

# 1. Transform - Group-wise Mean
df["City_Average"] = df.groupby("City")["Marks"].transform("mean")

print("\nGroup-wise Average:")
print(df[["Name", "City", "Marks", "City_Average"]])

# 2. Group-wise Normalization
df["Normalized_Marks"] = (
    df.groupby("City")["Marks"]
    .transform(
        lambda x: (x - x.min()) / (x.max() - x.min())
        if x.max() != x.min()
        else 0
    )
)

print("\nGroup-wise Normalization:")
print(df[["Name", "City", "Marks", "Normalized_Marks"]])


# ==================================================
# TOPIC 34: GROUP FILTERING
# ==================================================

print("\n========== TOPIC 34: GROUP FILTERING ==========")

# 1. Filter - Groups having average marks >= 80
filtered_groups = df.groupby("City").filter(
    lambda x: x["Marks"].mean() >= 80
)

print("\nGroups with Average Marks >= 80:")
print(filtered_groups[["Name", "City", "Marks"]])

# 2. Conditional Group Selection
print("\nGroups having more than 2 students:")
selected_groups = df.groupby("City").filter(
    lambda x: len(x) > 2
)

print(selected_groups[["Name", "City", "Marks"]])


# ==================================================
# TOPIC 35: MULTI-INDEX RESULTS
# ==================================================

print("\n========== TOPIC 35: MULTI-INDEX RESULTS ==========")

# 1. MultiIndex Grouping
multi_index_result = df.groupby(
    ["City", "Department"]
)["Marks"].mean()

print("\nMultiIndex Result:")
print(multi_index_result)

# 2. Reset Index
print("\nAfter Reset Index:")
reset_result = multi_index_result.reset_index()
print(reset_result)

# 3. Grouped Summary
print("\nGrouped Summary:")
summary = df.groupby(
    ["City", "Department"]
).agg(
    Total_Marks=("Marks", "sum"),
    Average_Marks=("Marks", "mean"),
    Student_Count=("Name", "count")
)

print(summary)

# Reset Index on Grouped Summary
print("\nGrouped Summary After Reset Index:")
print(summary.reset_index())



