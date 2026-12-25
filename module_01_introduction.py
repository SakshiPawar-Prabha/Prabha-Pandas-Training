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