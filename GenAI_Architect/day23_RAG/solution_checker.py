import sys
import os

def check_day23():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day23_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day23_task.py not found!")
            return

        import day23_task as student_code
        
        # Check if they generated a prompt with context
        prompt = student_code.prompt_to_ai
        if "CONTEXT:" in prompt and "25 days" in prompt:
            print("🎉 DAY 23 SUCCESS! 📚🔍")
            print("You've built a retrieval system. Your AI just got an 'Open Book'!")
        else:
            print("❌ The generated prompt is missing the correct context or structure.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day23()
