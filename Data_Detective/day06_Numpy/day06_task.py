# Day 6 Task: NumPy Experiment
import numpy as np

# 1. Create an array called 'measurements'
measurements = np.array([1.2, 2.5, 3.8, 4.1])

# 2. Multiply the whole array by 2
double_measurements = measurements * 2

# 3. Calculate the mean (average)
average = np.mean(measurements)

print(f"Original: {measurements}")
print(f"Doubled: {double_measurements}")
print(f"Average: {average}")
