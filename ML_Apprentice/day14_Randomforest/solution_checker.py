import sys
import os

def check_day14():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day14_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day14_task.py not found!")
            return

        import day14_task as student_code
        from sklearn.ensemble import RandomForestClassifier
        
        # Check if they used RandomForest
        if isinstance(student_code.model, RandomForestClassifier):
            if student_code.accuracy > 0.9:
                print("🎉 DAY 14 SUCCESS! 🌲🌲🌲")
                print("You've mastered the crowd! Your AI is robust and reliable.")
                print("MASTER BADGE UNLOCKED: 🧠 ML APPRENTICE")
            else:
                print(f"❌ Accuracy seems low ({student_code.accuracy}). Check your model parameters.")
        else:
            print("❌ Model is not a RandomForestClassifier.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day14()
