# -----------------------------------------
# Task 3: NumPy Mathematical & Statistical Operations
# Name: Poorvi Malvi
# -----------------------------------------

import numpy as np

print("========== NumPy Mathematical & Statistical Operations ==========\n")

# Numerical dataset
data = np.array([10, 20, 30, 40, 50])

print("Dataset:")
print(data)

# -----------------------------------------
# Mathematical Operations
# -----------------------------------------

print("\n----- Mathematical Operations -----")

addition = data + 5
subtraction = data - 5
multiplication = data * 2
division = data / 2

print("Addition (Array + 5):")
print(addition)

print("\nSubtraction (Array - 5):")
print(subtraction)

print("\nMultiplication (Array * 2):")
print(multiplication)

print("\nDivision (Array / 2):")
print(division)

# -----------------------------------------
# Statistical Operations
# -----------------------------------------

print("\n----- Statistical Operations -----")

print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Minimum:", np.min(data))
print("Maximum:", np.max(data))
print("Standard Deviation:", np.std(data))
print("Sum:", np.sum(data))