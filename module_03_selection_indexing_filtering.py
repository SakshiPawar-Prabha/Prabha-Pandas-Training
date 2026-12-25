import pandas as pd

# Topic 11: Column selection

# Sample DataFrame
data = {
    "Name": ["Sakshi", "Aakanksha", "Rahul", "Priya"],
    "Age": [22, 21, 23, 22],
    "Marks": [85, 90, 78, 88],
    "City": ["Jalna", "Pune", "Mumbai", "Nashik"]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 1. Select Single Column
print("\n--- Single Column Selection ---")
print(df["Name"])

# 2. Select Multiple Columns
print("\n--- Multiple Column Selection ---")
print(df[["Name", "Marks"]])

# 3. Bracket Notation
print("\n--- Bracket Notation ---")
print(df["Age"])


# Topic 12: Label Indexing

# 1. Select row using loc[]
print("\n--- Using loc[] ---")
print(df.loc[0])

# 2. Select multiple rows
print("\n--- Multiple Rows using loc[] ---")
print(df.loc[0:2])

# 3. Select specific row and column
print("\n--- Specific Value using loc[] ---")
print(df.loc[1, "Name"])

# 4. Select single value using at[]
print("\n--- Using at[] ---")
print(df.at[2, "Marks"])

# 5. Label Slicing
print("\n--- Label Slicing ---")
print(df.loc[1:3, "Name":"Marks"])


# Topic 13: Position Indexing

# 1. Select row using iloc[]
print("\n--- Using iloc[] ---")
print(df.iloc[0])

# 2. Select multiple rows
print("\n--- Multiple Rows using iloc[] ---")
print(df.iloc[0:3])

# 3. Select specific row and column
print("\n--- Specific Value using iloc[] ---")
print(df.iloc[1, 0])

# 4. Select single value using iat[]
print("\n--- Using iat[] ---")
print(df.iat[2, 2])

# 5. Position Slicing
print("\n--- Position Slicing ---")
print(df.iloc[0:3, 0:3])


# Topic 14: Boolean Filtering

# 1. Filter students with marks greater than 80
print("\n--- Marks Greater Than 80 ---")
print(df[df["Marks"] > 80])

# 2. Multiple Conditions
print("\n--- Multiple Conditions ---")
print(df[(df["Marks"] > 80) & (df["Age"] >= 22)])

# 3. Using isin()
print("\n--- Using isin() ---")
print(df[df["City"].isin(["Jalna", "Pune"])])

# 4. Using between()
print("\n--- Using between() ---")
print(df[df["Marks"].between(80, 90)])

# 5. Using query()
print("\n--- Using query() ---")
print(df.query("Marks > 80"))


# Topic 15: Index Operations

# 1. Using set_index()
print("\n--- Using set_index() ---")
df_indexed = df.set_index("Name")
print(df_indexed)

# 2. Using reset_index()
print("\n--- Using reset_index() ---")
print(df_indexed.reset_index())

# 3. Using reindex()
print("\n--- Using reindex() ---")
print(df.reindex([2, 0, 3, 1]))
