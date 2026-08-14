# -----------------------------------------
# Task 4: Pandas Series & DataFrame
# Name: Poorvi Malvi
# -----------------------------------------

import pandas as pd

print("========== Pandas Series & DataFrame ==========\n")

# -----------------------------------------
# 1. Creating a Pandas Series
# -----------------------------------------

marks = pd.Series([85, 78, 92, 67, 88])

print("----- Pandas Series -----")
print(marks)

# -----------------------------------------
# 2. Creating a DataFrame
# -----------------------------------------

students = {
    "Name": ["Poorvi", "Rahul", "Anjali", "Aman", "Priya"],
    "Age": [20, 21, 20, 22, 21],
    "Branch": [
        "Data Science",
        "Computer Science",
        "Data Science",
        "Information Technology",
        "Data Science"
    ],
    "Marks": [85, 78, 92, 67, 88]
}

df = pd.DataFrame(students)

print("\n----- Student DataFrame -----")
print(df)

# -----------------------------------------
# 3. Displaying Column Names
# -----------------------------------------

print("\n----- Column Names -----")
print(df.columns)

# -----------------------------------------
# 4. Displaying Index
# -----------------------------------------

print("\n----- DataFrame Index -----")
print(df.index)

# -----------------------------------------
# 5. Adding a New Column
# -----------------------------------------

df["Result"] = ["Pass", "Pass", "Pass", "Pass", "Pass"]

print("\n----- Updated DataFrame -----")
print(df)