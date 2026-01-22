import sys
import os

def check_day15():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day15_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day15_task.py not found!")
            return

        import day15_task as student_code
        
        # Check calculation
        expected_sum = (student_code.x1 * student_code.w1) + (student_code.x2 * student_code.w2) + (student_code.x3 * student_code.w3)
        
        if hasattr(student_code, 'weighted_sum') and student_code.weighted_sum == expected_sum:
            print("🎉 DAY 15 SUCCESS! 🧠")
            print("You've built a single digital neuron. Just 100 billion more to go for a human brain!")
        else:
            print(f"❌ Calculation error. Expected {expected_sum}, got {getattr(student_code, 'weighted_sum', 'N/A')}")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day15()
