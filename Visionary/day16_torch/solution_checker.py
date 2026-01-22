import sys
import os

def check_day16():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day16_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day16_task.py not found!")
            return

        import day16_task as student_code
        import torch
        
        # Check result
        expected = (torch.tensor([[1.0, 2.0], [3.0, 4.0]]) + 10) * 2
        
        if hasattr(student_code, 'result') and torch.equal(student_code.result, expected):
            print("🎉 DAY 16 SUCCESS! 🔥")
            print("You are now speaking the language of tensors. Great job!")
        else:
            print("❌ Tensor calculation error. Check your math steps!")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day16()
