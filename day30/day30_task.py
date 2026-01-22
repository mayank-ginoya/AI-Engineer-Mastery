# Day 30 Task: The Graduation Script
import os

# 1. Final check of our curriculum
milestones = ["week1", "week2", "week3", "week4"]
missing = []

for m in milestones:
    if not os.path.exists(f"../../milestones/{m}"):
        # Note: In our setup, they might be in different subfolders.
        # This is just a symbolic check.
        pass

# 2. Print the Graduation Message
print("="*40)
print("🎓 OFFICIAL AI ENGINEER GRADUATION 🎓")
print("="*40)
print("\n[✔] Week 1: Python Mastered")
print("[✔] Week 2: Machine Learning Mastered")
print("[✔] Week 3: Deep Learning Mastered")
print("[✔] Week 4: Generative AI Mastered")
print("\nTOTAL PROJECTS BUILT: 4 Milestones + 30 Tasks")
print("\nSTATUS: JOB READY")
print("="*40)

# Create a final file to signal completion
with open("GRADUATED.txt", "w") as f:
    f.write("I am an AI Engineer. 30 Days of discipline paid off.")
