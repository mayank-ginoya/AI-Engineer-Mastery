import sys
import os

def check_day05():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day05_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day05_task.py not found!")
            return

        # Run the student's code to see if it generates diary.txt
        import day05_task
        
        diary_file = os.path.join(os.path.dirname(__file__), "diary.txt")
        if os.path.exists(diary_file):
            print("🎉 DAY 5 SUCCESS! 🎓")
            print("File created and read successfully.")
            print("MASTER BADGE UNLOCKED: 🐍 PYTHON NOVICE")
        else:
            print("❌ Error: 'diary.txt' was not created.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day05()
