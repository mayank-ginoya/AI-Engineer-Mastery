import sys
import os

def check_day24():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day24_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day24_task.py not found!")
            return

        import day24_task as student_code
        
        # Check if they found the Pasta Cooking Tips
        if student_code.result == "Pasta Cooking Tips":
            print("🎉 DAY 24 SUCCESS! 📂🤖")
            print("You've mastered the concept of Semantic Search. You're ready for million-document AI!")
        else:
            print(f"❌ Logic error. Expected 'Pasta Cooking Tips', but got '{student_code.result}'")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day24()
