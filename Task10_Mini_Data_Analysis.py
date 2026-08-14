import pandas as pd
import numpy as np

# -----------------------------------------
# 1. Load the dataset
# -----------------------------------------

df = pd.read_csv("C:/Users/HP1/Desktop/Week2_Numpy_Pandas_Assignment/dataset/student_performance.csv")

print("===== STUDENT PERFORMANCE DATASET =====")
print(df)


# -----------------------------------------
# 2. Data Inspection
# -----------------------------------------

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== DATASET INFORMATION =====")
print(df.info())

print("\n===== DATASET SHAPE =====")
print("Rows and Columns:", df.shape)

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())


# -----------------------------------------
# 3. Check Missing Values
# -----------------------------------------

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())


# -----------------------------------------
# 4. Handle Missing Values
# -----------------------------------------

# Fill missing numerical values with column mean
numeric_columns = ["Maths", "Science", "English", "Attendance"]

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].mean())

print("\n===== DATA AFTER HANDLING MISSING VALUES =====")
print(df)


# -----------------------------------------
# 5. Calculate Average Marks
# -----------------------------------------

df["Average_Marks"] = np.mean(
    df[["Maths", "Science", "English"]],
    axis=1
)

print("\n===== AVERAGE MARKS =====")
print(df[["Student_ID", "Name", "Average_Marks"]])


# -----------------------------------------
# 6. Filtering Data
# -----------------------------------------

print("\n===== STUDENTS WITH AVERAGE MARKS ABOVE 85 =====")

high_performers = df[df["Average_Marks"] > 85]

print(
    high_performers[
        ["Student_ID", "Name", "Department", "Average_Marks"]
    ]
)


# Multiple filtering conditions
print("\n===== STUDENTS WITH HIGH MARKS AND ATTENDANCE =====")

high_attendance = df[
    (df["Average_Marks"] > 85) &
    (df["Attendance"] > 90)
]

print(
    high_attendance[
        ["Student_ID", "Name", "Average_Marks", "Attendance"]
    ]
)


# -----------------------------------------
# 7. Sorting Data
# -----------------------------------------

print("\n===== TOP STUDENTS BY AVERAGE MARKS =====")

sorted_students = df.sort_values(
    by="Average_Marks",
    ascending=False
)

print(
    sorted_students[
        ["Student_ID", "Name", "Department", "Average_Marks"]
    ]
)


# -----------------------------------------
# 8. GroupBy Analysis
# -----------------------------------------

print("\n===== DEPARTMENT-WISE AVERAGE MARKS =====")

department_analysis = df.groupby("Department")[
    ["Maths", "Science", "English", "Average_Marks"]
].mean()

print(department_analysis)


print("\n===== DEPARTMENT-WISE STUDENT COUNT =====")

student_count = df.groupby("Department")["Student_ID"].count()

print(student_count)


# -----------------------------------------
# 9. Pivot Table
# -----------------------------------------

print("\n===== PIVOT TABLE =====")

pivot_table = pd.pivot_table(
    df,
    values="Average_Marks",
    index="Department",
    columns="Gender",
    aggfunc="mean"
)

print(pivot_table)


# -----------------------------------------
# 10. NumPy Statistical Analysis
# -----------------------------------------

average_marks = df["Average_Marks"].to_numpy()

print("\n===== NUMPY STATISTICAL ANALYSIS =====")

print("Overall Mean:", np.mean(average_marks))
print("Median:", np.median(average_marks))
print("Minimum:", np.min(average_marks))
print("Maximum:", np.max(average_marks))
print("Standard Deviation:", np.std(average_marks))


# -----------------------------------------
# 11. Find Best Student
# -----------------------------------------

best_student = df.loc[df["Average_Marks"].idxmax()]

print("\n===== BEST PERFORMING STUDENT =====")

print("Name:", best_student["Name"])
print("Department:", best_student["Department"])
print("Average Marks:", best_student["Average_Marks"])


# -----------------------------------------
# 12. Export Cleaned Dataset
# -----------------------------------------

output_file = "cleaned_student_performance.csv"

df.to_csv(output_file, index=False)

print("\n===== EXPORT =====")
print("Cleaned dataset exported successfully as:", output_file)


# -----------------------------------------
# 13. Verify Exported Dataset
# -----------------------------------------

verified_data = pd.read_csv(output_file)

print("\n===== VERIFIED EXPORTED DATA =====")
print(verified_data.head())