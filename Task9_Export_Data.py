import pandas as pd

# Create a sample DataFrame
data = {
    "Student_ID": [101, 102, 103, 104, 105],
    "Name": ["Aarav", "Priya", "Rahul", "Ananya", "Rohan"],
    "Department": ["Data Science", "Computer Science", "Data Science", "Computer Science", "Data Science"],
    "Marks": [85, 92, 78, 88, 95]
}

df = pd.DataFrame(data)

# Display original DataFrame
print("Original DataFrame:")
print(df)

# Export DataFrame to CSV
output_file = "processed_student_data.csv"
df.to_csv(output_file, index=False)

print("\nData successfully exported to:", output_file)

# Read the exported CSV file
exported_df = pd.read_csv(output_file)

# Display exported data
print("\nData from Exported CSV File:")
print(exported_df)