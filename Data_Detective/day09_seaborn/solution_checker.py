import sys
import os

def check_day09():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day09_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day09_task.py not found!")
            return

        with open(task_file, "r") as f:
            content = f.read()
        
        passed = True
        if "sns.histplot" not in content:
            print("❌ Missing sns.histplot() call!")
            passed = False
        
        if passed:
            print("🎉 DAY 9 SUCCESS! 🎨")
            print("Your data visualization skills are now industry-standard.")
        else:
            print("❌ Check your Seaborn plotting code!")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day09()
