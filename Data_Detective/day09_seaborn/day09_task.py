# Day 9 Task: The Score Distribution
import seaborn as sns
import matplotlib.pyplot as plt
import random

# 1. Create a list of 20 random 'Test Scores' between 40 and 100
scores = [random.randint(40, 100) for _ in range(20)]

# 2. Use sns.histplot to see the distribution
sns.histplot(scores, kde=True, color='blue')

# 3. Add a Title
plt.title("Class Exam Scores Distribution")
plt.xlabel("Score")
plt.ylabel("Number of Students")

# 4. Show the plot
print("Plotting the score distribution...")
plt.show()
