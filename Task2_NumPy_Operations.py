# -----------------------------------------
# Task 2: NumPy Indexing, Slicing & Reshaping
# Name: Poorvi Malvi
# -----------------------------------------

import numpy as np

print("========== NumPy Indexing, Slicing & Reshaping ==========\n")

# -----------------------------------------
# 1. One-dimensional array
# -----------------------------------------

numbers = np.array([10, 20, 30, 40, 50, 60, 70, 80])

print("Original 1-D Array:")
print(numbers)

# Indexing
print("\n----- Indexing -----")
print("First Element:", numbers[0])
print("Fourth Element:", numbers[3])
print("Last Element:", numbers[-1])

# Slicing
print("\n----- Slicing -----")
print("Elements from index 1 to 4:", numbers[1:5])
print("First four elements:", numbers[:4])
print("Last three elements:", numbers[-3:])

# -----------------------------------------
# 2. Two-dimensional array
# -----------------------------------------

matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("\n----- Two-Dimensional Array -----")
print(matrix)

# Accessing specific elements
print("\nElement at Row 1, Column 2:", matrix[0, 1])
print("Element at Row 3, Column 3:", matrix[2, 2])

# Accessing rows
print("\n----- Row Access -----")
print("First Row:", matrix[0])
print("Second Row:", matrix[1])

# Accessing columns
print("\n----- Column Access -----")
print("First Column:", matrix[:, 0])
print("Second Column:", matrix[:, 1])

# -----------------------------------------
# 3. Reshaping
# -----------------------------------------

original = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

print("\n----- Reshaping -----")

print("Original Array:")
print(original)

reshaped = original.reshape(3, 4)

print("\nReshaped Array (3 x 4):")
print(reshaped)

print("\nOriginal Shape:", original.shape)
print("Reshaped Shape:", reshaped.shape)