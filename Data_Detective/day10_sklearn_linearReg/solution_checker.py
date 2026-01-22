import sys
import os

def check_day10():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day10_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day10_task.py not found!")
            return

        import day10_task as student_code
        import numpy as np
        
        # Check prediction
        if np.isclose(student_code.predicted_score[0], 100):
            print("🎉 DAY 10 SUCCESS! 🔮")
            print("You've built your first predicting machine. The future looks bright!")
        else:
            print(f"❌ Prediction incorrect. Expected 100, got {student_code.predicted_score[0]}")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day10()
