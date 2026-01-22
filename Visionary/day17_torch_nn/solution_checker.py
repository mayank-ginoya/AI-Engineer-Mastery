import sys
import os

def check_day17():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day17_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day17_task.py not found!")
            return

        import day17_task as student_code
        import torch
        
        # Check if shape changed from 28 to 14
        if student_code.shrunk_image.shape[2] == 14:
            print("🎉 DAY 17 SUCCESS! 🖼️")
            print("You've mastered image pooling. You're helping AI see the big picture!")
        else:
            print(f"❌ Shape error. Expected height 14, got {student_code.shrunk_image.shape[2]}")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day17()
