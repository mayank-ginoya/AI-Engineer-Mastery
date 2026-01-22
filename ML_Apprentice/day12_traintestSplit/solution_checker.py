import sys
import os

def check_day12():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day12_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day12_task.py not found!")
            return

        import day12_task as student_code
        
        # Check if they split the data
        if student_code.X_train.shape[0] == 120 and student_code.X_test.shape[0] == 30:
            if student_code.accuracy > 0.8:
                print("🎉 DAY 12 SUCCESS! 📝")
                print("You're testing your AI fairly. This is the hallmark of a pro engineer!")
            else:
                print(f"❌ Accuracy is lower than expected ({student_code.accuracy}). Check your training.")
        else:
            print(f"❌ Split sizes incorrect. Expected 120/30, got {student_code.X_train.shape[0]}/{student_code.X_test.shape[0]}.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day12()
