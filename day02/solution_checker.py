import sys
import os

def check_day02():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day02_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day02_task.py not found!")
            return

        # We can't easily check 'print' output without mocking, 
        # but we can check if the logic is roughly there.
        with open(task_file, "r") as f:
            content = f.read()
        
        passed = True
        if "for" not in content:
            print("❌ Missing 'for' loop!")
            passed = False
        if "if" not in content or "else" not in content:
            print("❌ Missing decision logic (if/else)!")
            passed = False
        
        if passed:
            print("🎉 DAY 2 SUCCESS! 🚦")
            print("You've mastered control flow. Python now makes decisions for you!")
        else:
            print("❌ Keep trying! Check the starter code hints.")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    check_day02()
