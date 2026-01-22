import sys
import os

def check_day20():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day20_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day20_task.py not found!")
            return

        import day20_task as student_code
        
        # Check if they found 'robot' as the primary connection
        if student_code.top_word == "robot":
            print("🎉 DAY 20 SUCCESS! 🤖✨")
            print("You've visualized how a Transformer focuses. You're ready for the big models!")
        else:
            print(f"❌ Logic error. Expected 'robot' to be the top word, but got '{student_code.top_word}'")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day20()
