# Module 01: Pandas Introduction and Setup
# Topic 1: Overview

import pandas as pd
import numpy as np

# 1. Pandas for Tabular Data

data = {
    "Name": ["Sakshi", "Priya", "Aakanksha"],
    "Age": [22, 21, 23],
    "Marks": [85, 90, 88]
}

df = pd.DataFrame(data)

print("Pandas DataFrame:")
print(df)


# 2. Relation to NumPy

array = np.array([10, 20, 30, 40])

print("\nNumPy Array:")
print(array)

series = pd.Series(array)

print("\nPandas Series:")
print(series)


# 3. Use of Pandas in AI/ML

print("\nAI/ML Data Analysis:")

print("Average Marks:", df["Marks"].mean())

print("Maximum Marks:", df["Marks"].max())

print("Minimum Marks:", df["Marks"].min())

# Topic 2: Installation

import pandas as pd

print("\nPandas Installation Successful!")
print("Pandas Version:", pd.__version__)


# Topic 3: Core Objects

import pandas as pd

# 1. Series
print("\n--- Series ---")

marks = pd.Series(
    [85, 90, 88],
    index=["Sakshi", "Priya", "Aakanksha"]
)

print(marks)

print("Series Labels:", marks.index)
print("Series Data Type:", marks.dtype)


# 2. DataFrame
print("\n--- DataFrame ---")

data = {
    "Name": ["Sakshi", "Priya", "Aakanksha"],
    "Age": [22, 21, 23],
    "Marks": [85, 90, 88]
}

df = pd.DataFrame(data)

print(df)

print("DataFrame Labels:", df.index)
print("Column Labels:", df.columns)
print("Data Types:")
print(df.dtypes)


# 3. Index
print("\n--- Index ---")

index = pd.Index(["Python", "Pandas", "NumPy"])

print(index)
print("First Label:", index[0])
print("Index Data Type:", index.dtype)

# Topic 4: Creating Data

import pandas as pd
import numpy as np

# 1. Creating Series using Series()

print("\n--- Creating Series ---")

series = pd.Series([10, 20, 30, 40])
print(series)


# 2. Creating DataFrame using DataFrame()

print("\n--- Creating DataFrame ---")

df = pd.DataFrame({
    "Name": ["Sakshi", "Priya", "Aakanksha"],
    "Marks": [85, 90, 88]
})

print(df)


# 3. Creating Data using Lists

print("\n--- Data from List ---")

names = ["Sakshi", "Priya", "Aakanksha"]
print(pd.Series(names))


# 4. Creating Data using Arrays

print("\n--- Data from Array ---")

marks = np.array([85, 90, 88])
print(pd.Series(marks))


# 5. Creating Data using Dictionaries

print("\n--- Data from Dictionary ---")

student = {
    "Name": "Sakshi",
    "Age": 22,
    "Marks": 85
}

print(pd.DataFrame([student]))


# Topic 5: Initial Inspection

import pandas as pd

data = {
    "Name": ["Sakshi", "Priya", "Aakanksha", "Riya", "Neha"],
    "Age": [22, 21, 23, 22, 20],
    "Marks": [85, 90, 88, 92, 80]
}

df = pd.DataFrame(data)

# 1. head()
print("\n--- Head ---")
print(df.head())

# 2. tail()
print("\n--- Tail ---")
print(df.tail())

# 3. sample()
print("\n--- Sample ---")
print(df.sample(2))

# 4. shape
print("\n--- Shape ---")
print(df.shape)

# 5. info()
print("\n--- Info ---")
df.info()

# 6. dtypes
print("\n--- Data Types ---")
print(df.dtypes)