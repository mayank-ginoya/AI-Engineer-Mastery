import sys
import os

def check_day11():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day11_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day11_task.py not found!")
            return

        import day11_task as student_code
        
        # Check prediction logic
        if student_code.prediction[0] == 0:
            print("🎉 DAY 11 SUCCESS! 🎩")
            print("You've built a classification brain. You can now sort the world!")
        else:
            print(f"❌ Prediction incorrect. Expected Spam (0), but got {student_code.prediction[0]}")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day11()
