import pandas as pd

# Sample DataFrames
df1 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Sakshi", "Priya", "Aakanksha"],
    "Marks": [85, 90, 88]
})

df2 = pd.DataFrame({
    "ID": [4, 5, 6],
    "Name": ["Rahul", "Amit", "Sneha"],
    "Marks": [75, 80, 95]
})

print("DataFrame 1:")
print(df1)

print("\nDataFrame 2:")
print(df2)


# ==================================================
# TOPIC 36: CONCATENATION
# ==================================================

print("\n========== TOPIC 36: CONCATENATION ==========")

# 1. Concatenate rows (axis=0)
print("\nConcatenate Rows:")
row_concat = pd.concat([df1, df2], axis=0)
print(row_concat)

# 2. Ignore Index
print("\nConcatenate with ignore_index:")
row_concat = pd.concat([df1, df2], ignore_index=True)
print(row_concat)

# 3. Concatenate columns (axis=1)
print("\nConcatenate Columns:")
column_concat = pd.concat(
    [df1[["Name"]], df2[["Marks"]]],
    axis=1
)
print(column_concat)


# ==================================================
# TOPIC 37: JOINS AND MERGES
# ==================================================

print("\n========== TOPIC 37: JOINS AND MERGES ==========")

students = pd.DataFrame({
    "ID": [1, 2, 3, 4],
    "Name": ["Sakshi", "Priya", "Aakanksha", "Rahul"]
})

results = pd.DataFrame({
    "ID": [2, 3, 4, 5],
    "Marks": [90, 88, 75, 80]
})

# 1. Inner Join
print("\nInner Join:")
print(pd.merge(students, results, on="ID", how="inner"))

# 2. Left Join
print("\nLeft Join:")
print(pd.merge(students, results, on="ID", how="left"))

# 3. Right Join
print("\nRight Join:")
print(pd.merge(students, results, on="ID", how="right"))

# 4. Outer Join
print("\nOuter Join:")
print(pd.merge(students, results, on="ID", how="outer"))

# 5. DataFrame Join
print("\nDataFrame Join:")
students_index = students.set_index("ID")
results_index = results.set_index("ID")

print(students_index.join(results_index, how="left"))


# ==================================================
# TOPIC 38: JOIN CHECKS
# ==================================================

print("\n========== TOPIC 38: JOIN CHECKS ==========")

# 1. Key Uniqueness
print("\nCheck Key Uniqueness:")
print("Students ID Unique:", students["ID"].is_unique)
print("Results ID Unique:", results["ID"].is_unique)

# 2. Validate One-to-One Relationship
print("\nValidate One-to-One:")
validated_merge = pd.merge(
    students,
    results,
    on="ID",
    how="inner",
    validate="one_to_one"
)
print(validated_merge)

# 3. Indicator
print("\nMerge with Indicator:")
indicator_merge = pd.merge(
    students,
    results,
    on="ID",
    how="outer",
    indicator=True
)
print(indicator_merge)

# 4. Unmatched Records
print("\nUnmatched Records:")
unmatched = indicator_merge[
    indicator_merge["_merge"] != "both"
]
print(unmatched)


# ==================================================
# TOPIC 39: PIVOT OPERATIONS
# ==================================================

print("\n========== TOPIC 39: PIVOT OPERATIONS ==========")

sales = pd.DataFrame({
    "Name": ["Sakshi", "Sakshi", "Priya", "Priya",
             "Aakanksha", "Aakanksha"],
    "Subject": ["Python", "SQL", "Python", "SQL",
                "Python", "SQL"],
    "Marks": [85, 90, 88, 92, 80, 86]
})

# 1. Pivot
print("\nPivot:")
pivot_result = sales.pivot(
    index="Name",
    columns="Subject",
    values="Marks"
)
print(pivot_result)

# 2. Pivot Table
print("\nPivot Table:")
pivot_table_result = sales.pivot_table(
    index="Name",
    columns="Subject",
    values="Marks",
    aggfunc="mean"
)
print(pivot_table_result)

# 3. Crosstab
print("\nCrosstab:")
print(pd.crosstab(sales["Name"], sales["Subject"]))


# ==================================================
# TOPIC 40: RESHAPING
# ==================================================

print("\n========== TOPIC 40: RESHAPING ==========")

wide_data = pd.DataFrame({
    "Name": ["Sakshi", "Priya", "Aakanksha"],
    "Python": [85, 90, 88],
    "SQL": [90, 92, 86],
    "Java": [80, 85, 89]
})

print("\nWide Format:")
print(wide_data)

# 1. Melt - Wide to Long Format
print("\nMelt - Long Format:")
long_data = pd.melt(
    wide_data,
    id_vars=["Name"],
    var_name="Subject",
    value_name="Marks"
)
print(long_data)

# 2. Stack
print("\nStack:")
stack_result = wide_data.set_index("Name").stack()
print(stack_result)

# 3. Unstack
print("\nUnstack:")
unstack_result = stack_result.unstack()
print(unstack_result)

