import sys
import os

def check_day07():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day07_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day07_task.py not found!")
            return

        import day07_task as student_code
        import pandas as pd
        
        # Check if DataFrame exists
        if hasattr(student_code, 'df') and isinstance(student_code.df, pd.DataFrame):
            # Check filtering
            if len(student_code.high_power_bots) == 2:
                print("🎉 DAY 7 SUCCESS! 🐼")
                print("You're now a Data Wrangler. This table-flipping power is essential!")
            else:
                print(f"❌ Filtering failed. Expected 2 bots, found {len(student_code.high_power_bots)}.")
        else:
            print("❌ DataFrame 'df' not found or incorrect.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day07()
