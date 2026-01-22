# Day 8 Task: The Energy Chart
import matplotlib.pyplot as plt

# 1. Data
days = [1, 2, 3, 4, 5, 6, 7]
energy_levels = [80, 75, 90, 60, 100, 45, 55]

# 2. Create the plot
plt.plot(days, energy_levels, color='green', marker='s')

# 3. Add Labels and Title
plt.title("Bot Energy Levels Over a Week")
plt.xlabel("Day of the Week")
plt.ylabel("Energy (%)")

# 4. Show the plot
print("Plotting your energy chart...")
plt.show()
