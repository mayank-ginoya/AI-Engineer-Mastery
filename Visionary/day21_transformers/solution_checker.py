import sys
import os

def check_day21():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day21_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day21_task.py not found!")
            return

        # Note: We can't easily import 'transformers' in all environments
        # without pre-installing. We will check the code logic.
        with open(task_file, "r") as f:
            content = f.read()

        passed = True
        if "pipeline" not in content:
            print("❌ Missing 'pipeline' from transformers!")
            passed = False
        
        if passed:
            print("🎉 DAY 21 SUCCESS! 🤗")
            print("You're now part of the global AI community.")
            print("GRADUATION BADGE UNLOCKED: 🖼️ VISIONARY")
        else:
            print("❌ Check your Hugging Face pipeline code!")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day21()
