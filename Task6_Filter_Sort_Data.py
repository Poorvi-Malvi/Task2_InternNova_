# -----------------------------------------
# Task 6: Selecting, Filtering & Sorting Data
# Name: Poorvi Malvi
# -----------------------------------------

import pandas as pd

print("========== Selecting, Filtering & Sorting Data ==========\n")

# Read the dataset
df = pd.read_csv("C:/Users/HP1/Desktop/Week2_Numpy_Pandas_Assignment/dataset/student_data.csv")

print("----- Original DataFrame -----")
print(df)

# -----------------------------------------
# 1. Selecting specific columns
# -----------------------------------------

print("\n----- Selected Columns -----")

selected_columns = df[["Name", "Branch", "Marks"]]

print(selected_columns)

# -----------------------------------------
# 2. Selecting specific rows
# -----------------------------------------

print("\n----- Selected Rows -----")

selected_rows = df.iloc[0:3]

print(selected_rows)

# -----------------------------------------
# 3. Filtering using one condition
# -----------------------------------------

print("\n----- Students with Marks >= 85 -----")

high_marks = df[df["Marks"] >= 85]

print(high_marks)

# -----------------------------------------
# 4. Filtering using multiple conditions
# -----------------------------------------

print("\n----- Students with Marks >= 80 AND Attendance >= 90 -----")

filtered_students = df[
    (df["Marks"] >= 80) & 
    (df["Attendance"] >= 90)
]

print(filtered_students)

# -----------------------------------------
# 5. Sorting in ascending order
# -----------------------------------------

print("\n----- Marks in Ascending Order -----")

ascending = df.sort_values(by="Marks", ascending=True)

print(ascending[["Name", "Marks"]])

# -----------------------------------------
# 6. Sorting in descending order
# -----------------------------------------

print("\n----- Marks in Descending Order -----")

descending = df.sort_values(by="Marks", ascending=False)

print(descending[["Name", "Marks"]])