import pandas as pd
import numpy as np

print("=" * 60)
print("MODULE 09: DATE AND TIME HANDLING")
print("=" * 60)


# ==========================================================
# TOPIC 41: DATETIME CONVERSION
# Subtopics: to_datetime(), format, errors, timezone concepts
# ==========================================================

print("\nTOPIC 41: DATETIME CONVERSION")

# 1. to_datetime()
print("\n1. to_datetime()")

dates = pd.Series([
    "2026-01-01",
    "2026-02-15",
    "2026-03-20"
])

converted_dates = pd.to_datetime(dates)

print(converted_dates)


# 2. Format
print("\n2. Format")

dates = pd.Series([
    "25-12-2026",
    "26-12-2026",
    "27-12-2026"
])

formatted_dates = pd.to_datetime(
    dates,
    format="%d-%m-%Y"
)

print(formatted_dates)


# 3. Errors
print("\n3. Errors")

dates = pd.Series([
    "2026-01-01",
    "Invalid Date",
    "2026-03-15"
])

# errors='coerce' converts invalid dates to NaT
result = pd.to_datetime(
    dates,
    errors="coerce"
)

print("Coerce:")
print(result)

# errors='raise' generates an error for invalid dates
print("\nRaise:")
try:
    print(pd.to_datetime(dates, errors="raise"))
except ValueError as e:
    print("Error:", e)

# errors='ignore' is deprecated in recent pandas versions.
# Use errors='coerce' or handle invalid values explicitly.


# 4. Timezone Concepts
print("\n4. Timezone Concepts")

# Time without timezone (Naive)
naive_time = pd.Timestamp("2026-01-01 10:00:00")

print("Naive Time:")
print(naive_time)

# Localize timezone
utc_time = naive_time.tz_localize("UTC")

print("\nUTC Time:")
print(utc_time)

# Convert timezone
india_time = utc_time.tz_convert("Asia/Kolkata")

print("\nIndia Time:")
print(india_time)


# ==========================================================
# TOPIC 42: DATETIME ACCESSORS
# Subtopics: dt.year, dt.month, dt.day, dt.dayofweek
# ==========================================================

print("\nTOPIC 42: DATETIME ACCESSORS")

df = pd.DataFrame({
    "Date": pd.to_datetime([
        "2026-01-01",
        "2026-02-15",
        "2026-03-20",
        "2026-04-25"
    ])
})

# 1. dt.year
df["Year"] = df["Date"].dt.year

# 2. dt.month
df["Month"] = df["Date"].dt.month

# 3. dt.day
df["Day"] = df["Date"].dt.day

# 4. dt.dayofweek
df["DayOfWeek"] = df["Date"].dt.day_of_week

print(df)


# ==========================================================
# TOPIC 43: TIME-BASED INDEXING
# Subtopics: DatetimeIndex, chronological sorting, date slicing
# ==========================================================

print("\nTOPIC 43: TIME-BASED INDEXING")

data = pd.DataFrame({
    "Date": [
        "2026-01-05",
        "2026-01-02",
        "2026-01-04",
        "2026-01-01",
        "2026-01-03"
    ],
    "Sales": [500, 200, 400, 100, 300]
})

data["Date"] = pd.to_datetime(data["Date"])

# 1. DatetimeIndex
data = data.set_index("Date")

print("\nDatetimeIndex:")
print(data.index)

# 2. Chronological Sorting
data = data.sort_index()

print("\nChronologically Sorted Data:")
print(data)

# 3. Date Slicing
print("\nDate Slicing:")

print(data.loc["2026-01-02":"2026-01-04"])


# ==========================================================
# TOPIC 44: RESAMPLING
# Subtopics: resample(), time buckets, aggregation, frequency
# ==========================================================

print("\nTOPIC 44: RESAMPLING")

daily_data = pd.DataFrame({
    "Date": pd.date_range(
        start="2026-01-01",
        periods=90,
        freq="D"
    ),
    "Sales": np.arange(100, 1000, 10)
})

daily_data = daily_data.set_index("Date")

print("\nDaily Data:")
print(daily_data.head())

# 1. resample()
print("\n1. Resample")

monthly_data = daily_data.resample("ME").sum()

print(monthly_data)

# 2. Time Buckets
print("\n2. Time Buckets")

# Group daily data into weekly buckets
weekly_data = daily_data.resample("W").sum()

print("Weekly Sales:")
print(weekly_data)

# 3. Aggregation
print("\n3. Aggregation")

monthly_aggregation = daily_data.resample("ME").agg({
    "Sales": ["sum", "mean", "min", "max"]
})

print(monthly_aggregation)

# 4. Frequency
print("\n4. Frequency")

# Daily frequency
print("Daily Frequency:")
print(daily_data.resample("D").sum().head())

# Weekly frequency
print("\nWeekly Frequency:")
print(daily_data.resample("W").sum())

# Monthly frequency
print("\nMonthly Frequency:")
print(daily_data.resample("ME").sum())


# ==========================================================
# TOPIC 45: WINDOW OPERATIONS
# Subtopics: rolling(), expanding(), shift(), pct_change()
# ==========================================================

print("\nTOPIC 45: WINDOW OPERATIONS")

df = pd.DataFrame({
    "Sales": [100, 200, 300, 400, 500, 600, 700]
})

# 1. rolling()
print("\n1. Rolling Operation")

df["Rolling_Mean"] = (
    df["Sales"].rolling(window=3).mean()
)

print(df[["Sales", "Rolling_Mean"]])

# 2. expanding()
print("\n2. Expanding Operation")

df["Expanding_Mean"] = (
    df["Sales"].expanding().mean()
)

print(df[["Sales", "Expanding_Mean"]])

# 3. shift()
print("\n3. Shift Operation")

df["Previous_Sales"] = df["Sales"].shift(1)

print(df[["Sales", "Previous_Sales"]])

# 4. pct_change()
print("\n4. Percentage Change")

df["Percentage_Change"] = (
    df["Sales"].pct_change() * 100
)

print(df[["Sales", "Percentage_Change"]])


# ==========================================================
# MODULE COMPLETED
# ==========================================================

print("\n" + "=" * 60)
print("MODULE 09 COMPLETED SUCCESSFULLY!")
print("=" * 60)