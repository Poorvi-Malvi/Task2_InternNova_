# -----------------------------------------
# Task 7: Handling Missing Values
# Name: Poorvi Malvi
# -----------------------------------------

import pandas as pd

print("========== Handling Missing Values ==========\n")

# Read dataset containing missing values
df = pd.read_csv("C:/Users/HP1/Desktop/Week2_Numpy_Pandas_Assignment/dataset/student_missing_data.csv")

# -----------------------------------------
# 1. Display dataset before handling missing values
# -----------------------------------------

print("----- Dataset Before Handling Missing Values -----")
print(df)

# -----------------------------------------
# 2. Identify missing values
# -----------------------------------------

print("\n----- Missing Value Identification -----")
print(df.isnull())

# -----------------------------------------
# 3. Count missing values in each column
# -----------------------------------------

print("\n----- Missing Values Count -----")
print(df.isnull().sum())

# -----------------------------------------
# 4. Remove rows containing missing values
# -----------------------------------------

df_removed = df.dropna()

print("\n----- Dataset After Removing Rows with Missing Values -----")
print(df_removed)

# -----------------------------------------
# 5. Fill missing values
# -----------------------------------------

df_filled = df.copy()

# Fill missing numerical values with column mean
df_filled["Age"] = df_filled["Age"].fillna(df_filled["Age"].mean())
df_filled["Marks"] = df_filled["Marks"].fillna(df_filled["Marks"].mean())
df_filled["Attendance"] = df_filled["Attendance"].fillna(
    df_filled["Attendance"].mean()
)

# Fill missing text values with "Unknown"
df_filled["City"] = df_filled["City"].fillna("Unknown")

print("\n----- Dataset After Filling Missing Values -----")
print(df_filled)

# -----------------------------------------
# 6. Check whether missing values remain
# -----------------------------------------

print("\n----- Missing Values After Filling -----")
print(df_filled.isnull().sum())