import sys
import os

def check_day22():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day22_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day22_task.py not found!")
            return

        with open(task_file, "r") as f:
            content = f.read()

        passed = True
        if "system_role" not in content.lower():
            print("❌ You didn't define a system role variable!")
            passed = False
        
        if passed:
            print("🎉 DAY 22 SUCCESS! 🤖💬")
            print("You've mastered the art of persona design. You're the director now!")
        else:
            print("❌ Refine your prompt engineering script.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day22()
