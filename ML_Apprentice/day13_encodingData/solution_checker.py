import sys
import os

def check_day13():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day13_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day13_task.py not found!")
            return

        import day13_task as student_code
        import pandas as pd
        
        # Check if missing value is filled
        if not student_code.df_encoded.isnull().values.any():
            # Check if columns are encoded
            if "Color_Red" in student_code.df_encoded.columns:
                print("🎉 DAY 13 SUCCESS! 🧹")
                print("Your data is clean and ready for AI digestion.")
            else:
                print("❌ One-Hot encoding (get_dummies) was not applied correctly.")
        else:
            print("❌ Missing values still exist in the data.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day13()
