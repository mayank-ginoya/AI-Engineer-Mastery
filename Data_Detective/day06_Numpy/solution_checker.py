import sys
import os

def check_day06():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day06_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day06_task.py not found!")
            return

        import day06_task as student_code
        import numpy as np
        
        # Check if they used numpy
        if not hasattr(student_code, 'np') and not hasattr(student_code, 'numpy'):
             print("❌ Error: NumPy not imported!")
             return

        # Check the logic
        if np.allclose(student_code.double_measurements, student_code.measurements * 2):
            if student_code.average == np.mean(student_code.measurements):
                print("🎉 DAY 6 SUCCESS! 🧮")
                print("You just performed 'Vectorized' math. This is how AI brains think!")
            else:
                 print("❌ Average calculation is incorrect.")
        else:
            print("❌ Double measurements calculation is incorrect.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day06()
