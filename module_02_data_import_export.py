# Module 02: Data Import and Export
# Topic 6: CSV and Text Files

import pandas as pd

# Creating sample data
data = {
    "Name": ["Sakshi", "Priya", "Aakanksha"],
    "Age": [22, 21, 23],
    "Marks": [85, 90, 88]
}

df = pd.DataFrame(data)

# 1. Creating CSV File
df.to_csv("students.csv", index=False)

# 2. Reading CSV File using read_csv()
print("\n--- Reading CSV File ---")
csv_data = pd.read_csv("students.csv")
print(csv_data)

# 3. Delimiter Example (Semicolon)
df.to_csv("students_semicolon.csv", sep=";", index=False)

print("\n--- Reading Semicolon Delimited File ---")
semicolon_data = pd.read_csv("students_semicolon.csv", sep=";")
print(semicolon_data)

# 4. Header Example
df.to_csv("students_no_header.csv", index=False, header=False)

print("\n--- Reading File Without Header ---")
no_header_data = pd.read_csv(
    "students_no_header.csv",
    header=None,
    names=["Name", "Age", "Marks"]
)
print(no_header_data)

# 5. Encoding Example
df.to_csv("students_utf8.csv", index=False, encoding="utf-8")

print("\n--- Reading UTF-8 Encoded File ---")
utf8_data = pd.read_csv("students_utf8.csv", encoding="utf-8")
print(utf8_data)

# 6. Creating Text File using Tab Delimiter
df.to_csv("students.txt", sep="\t", index=False)

# 7. Reading Text File using read_table()
print("\n--- Reading Text File ---")
text_data = pd.read_table("students.txt")
print(text_data) 


# Topic 7: Excel Files

# Creating sample data
data = {
    "Name": ["Sakshi", "Priya", "Aakanksha"],
    "Age": [22, 21, 23],
    "Marks": [85, 90, 88]
}

df = pd.DataFrame(data)

# 1. Writing Excel File
df.to_excel("students.xlsx", index=False, sheet_name="Students")

# 2. Reading Excel File
print("\n--- Reading Excel File ---")
excel_data = pd.read_excel("students.xlsx")
print(excel_data)

# 3. Reading Specific Sheet
print("\n--- Reading Specific Sheet ---")
sheet_data = pd.read_excel("students.xlsx", sheet_name="Students")
print(sheet_data)

# 4. Using ExcelWriter
with pd.ExcelWriter("student_report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Student_Data", index=False)

    df.to_excel(writer, sheet_name="Marks_Report", index=False)

print("\nExcel files created successfully!")



# Topic 8: JSON and SQL

import pandas as pd
import sqlite3

# 1. Creating JSON File
df.to_json("students.json", orient="records", indent=4)

# 2. Reading JSON File
print("\n--- Reading JSON File ---")
json_data = pd.read_json("students.json")
print(json_data)

# 3. Database Connection
connection = sqlite3.connect("students.db")

# Creating SQL Table
df.to_sql("students", connection, if_exists="replace", index=False)

# 4. Reading SQL Data using read_sql()
print("\n--- Reading SQL Data ---")

sql_data = pd.read_sql("SELECT * FROM students", connection)
print(sql_data)

# Closing Database Connection
connection.close()

print("\nJSON and SQL operations completed successfully!")



# Topic 9: Column Parsing

import pandas as pd

# Creating sample CSV data
data = {
    "Name": ["Sakshi", "Priya", "Aakanksha"],
    "Age": [22, 21, 23],
    "Marks": [85, 90, 88],
    "Date": ["2026-12-20", "2026-12-21", "2026-12-22"],
    "City": ["Jalna", "Pune", "Mumbai"]
}

df = pd.DataFrame(data)

df.to_csv("student_details.csv", index=False)

# 1. usecols
print("\n--- Selecting Specific Columns ---")
data1 = pd.read_csv("student_details.csv", usecols=["Name", "Marks"])
print(data1)

# 2. dtype
print("\n--- Setting Data Types ---")
data2 = pd.read_csv("student_details.csv", dtype={"Name": str, "Age": int})
print(data2.dtypes)

# 3. parse_dates
print("\n--- Parsing Dates ---")
data3 = pd.read_csv("student_details.csv", parse_dates=["Date"])
print(data3)
print(data3.dtypes)

# 4. na_values
df.loc[1, "Marks"] = None
df.to_csv("student_missing.csv", index=False)

print("\n--- Handling Missing Values ---")
data4 = pd.read_csv("student_missing.csv", na_values=["NA", ""])
print(data4)



# Topic 10: Export Formats

# 1. Export to CSV
print("\n--- Exporting CSV ---")
df.to_csv("export_students.csv", index=False)
print("CSV file exported successfully!")

# 2. Export to Excel
print("\n--- Exporting Excel ---")
df.to_excel("export_students.xlsx", index=False)
print("Excel file exported successfully!")

# 3. Export to JSON
print("\n--- Exporting JSON ---")
df.to_json("export_students.json", orient="records", indent=4)
print("JSON file exported successfully!")

# 4. Export to Parquet
print("\n--- Exporting Parquet ---")
df.to_parquet("export_students.parquet", index=False)
print("Parquet file exported successfully!")

# Reading Parquet File
print("\n--- Reading Parquet File ---")
parquet_data = pd.read_parquet("export_students.parquet")
print(parquet_data)