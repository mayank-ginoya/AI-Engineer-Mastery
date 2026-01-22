import sys
import os

def check_day27():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day27_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day27_task.py not found!")
            return

        with open(task_file, "r") as f:
            content = f.read()
        
        passed = True
        if "FastAPI()" not in content:
            print("❌ FastAPI app not initialized!")
            passed = False
        if "@app.post" not in content:
            print("❌ Missing POST endpoint!")
            passed = False
        
        if passed:
            print("🎉 DAY 27 SUCCESS! 🌐⚡")
            print("You've built a production-ready gateway. Your AI can now talk to the web!")
        else:
            print("❌ Refine your FastAPI script.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day27()
