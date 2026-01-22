import sys
import os

def check_day03():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day03_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day03_task.py not found!")
            return

        import day03_task as student_code
        
        # Check if function exists
        if hasattr(student_code, 'ai_booster'):
            result = student_code.ai_booster(10)
            if result == 100:
                print("🎉 DAY 3 SUCCESS! 🎁")
                print("You're building modular code like a pro.")
            else:
                print(f"❌ ai_booster(10) returned {result} instead of 100.")
        else:
            print("❌ Function 'ai_booster' not found in your file.")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    check_day03()
