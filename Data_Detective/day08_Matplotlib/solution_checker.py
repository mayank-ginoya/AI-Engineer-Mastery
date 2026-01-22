import sys
import os

def check_day08():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day08_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day08_task.py not found!")
            return

        with open(task_file, "r") as f:
            content = f.read()
        
        passed = True
        if "plt.plot" not in content:
            print("❌ Missing plt.plot() call!")
            passed = False
        if "plt.show" not in content:
            print("❌ Missing plt.show() call!")
            passed = False
        
        if passed:
            print("🎉 DAY 8 SUCCESS! 📊")
            print("You're a data artist now. Great charts lead to great AI insights.")
        else:
            print("❌ Keep polishing your graph code!")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day08()
