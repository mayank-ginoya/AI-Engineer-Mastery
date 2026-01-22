import sys
import os

def check_day29():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day29_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day29_task.py not found!")
            return

        import day29_task as student_code
        
        # Check if they redacted the password
        if "[REDACTED]" in student_code.clean_output and "password" not in student_code.clean_output.lower():
            print("🎉 DAY 29 SUCCESS! ⚖️🔍")
            print("You are a responsible AI Architect. Safety first!")
        else:
            print("❌ The guardrail didn't properly redact the sensitive information.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day29()
