# -----------------------------------------
# Task 8: Merge, Concatenate, GroupBy & Pivot Table
# Name: Poorvi Malvi
# -----------------------------------------

import pandas as pd

print("========== Merge, Concatenate, GroupBy & Pivot Table ==========\n")


# =========================================================
# 1. CREATE TWO DATAFRAMES FOR MERGING
# =========================================================

students = pd.DataFrame({
    "Student_ID": [101, 102, 103, 104, 105],
    "Name": ["Poorvi", "Rahul", "Anjali", "Aman", "Priya"],
    "Branch": [
        "Data Science",
        "Computer Science",
        "Data Science",
        "Information Technology",
        "Data Science"
    ]
})

performance = pd.DataFrame({
    "Student_ID": [101, 102, 103, 104, 105],
    "Marks": [85, 78, 92, 67, 88],
    "Attendance": [92, 88, 95, 76, 91]
})


# =========================================================
# 2. MERGE
# =========================================================

print("----- Students DataFrame -----")
print(students)

print("\n----- Performance DataFrame -----")
print(performance)

merged_data = pd.merge(
    students,
    performance,
    on="Student_ID"
)

print("\n----- Merged DataFrame -----")
print(merged_data)


# =========================================================
# 3. CONCATENATE
# =========================================================

students_part1 = pd.DataFrame({
    "Student_ID": [101, 102, 103],
    "Name": ["Poorvi", "Rahul", "Anjali"],
    "Marks": [85, 78, 92]
})

students_part2 = pd.DataFrame({
    "Student_ID": [104, 105, 106],
    "Name": ["Aman", "Priya", "Rohan"],
    "Marks": [67, 88, 73]
})

concatenated_data = pd.concat(
    [students_part1, students_part2],
    ignore_index=True
)

print("\n----- Concatenated DataFrame -----")
print(concatenated_data)


# =========================================================
# 4. GROUPBY
# =========================================================

print("\n----- GroupBy Analysis by Branch -----")

grouped_data = merged_data.groupby("Branch")["Marks"].agg(
    ["sum", "mean", "count", "min", "max"]
)

print(grouped_data)


# =========================================================
# 5. PIVOT TABLE
# =========================================================

print("\n----- Pivot Table -----")

pivot_table = pd.pivot_table(
    merged_data,
    values="Marks",
    index="Branch",
    aggfunc=["mean", "sum", "count", "min", "max"]
)

print(pivot_table)