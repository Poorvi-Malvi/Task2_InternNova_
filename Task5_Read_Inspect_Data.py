# -----------------------------------------
# Task 5: Reading & Inspecting Data
# Name: Poorvi Malvi
# -----------------------------------------

import pandas as pd

print("========== Reading & Inspecting Data ==========\n")

# Reading the CSV file
df = pd.read_csv("C:/Users/HP1/Desktop/Week2_Numpy_Pandas_Assignment/dataset/student_data.csv")

# Display first 5 rows
print("----- First 5 Rows -----")
print(df.head())

# Display last 5 rows
print("\n----- Last 5 Rows -----")
print(df.tail())

# Number of rows and columns
print("\n----- Dataset Shape -----")
print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])

# Display column names
print("\n----- Column Names -----")
print(df.columns.tolist())

# Display data types
print("\n----- Data Types -----")
print(df.dtypes)

# Display dataset information
print("\n----- Dataset Information -----")
df.info()

# Display descriptive statistics
print("\n----- Descriptive Statistics -----")
print(df.describe())