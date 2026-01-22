# Day 5 Task: The Bot's Diary
import os

filename = os.path.join(os.path.dirname(__file__), "diary.txt")

try:
    # 1. Write to the file
    with open(filename, "w") as f:
        f.write("Day 5 Milestone: \nI have mastered the basics of Python! \nToday I learned how to save data to files and handle errors. \nThis is the first step towards building persistent AI systems.")
    
    # 2. Read from the file
    with open(filename, "r") as f:
        diary_content = f.read()
        print("--- Diary Entry ---")
        print(diary_content)
        print("------------------")

except Exception as e:
    print(f"Error occurred: {e}")
