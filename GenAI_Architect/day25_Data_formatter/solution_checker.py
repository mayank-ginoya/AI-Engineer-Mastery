import sys
import os

def check_day25():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day25_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day25_task.py not found!")
            return

        import day25_task as student_code
        
        # Check if the jsonl file exists
        training_file = os.path.join(os.path.dirname(__file__), "training_data.jsonl")
        if os.path.exists(training_file):
            # Check number of lines
            with open(training_file, "r") as f:
                lines = f.readlines()
                if len(lines) >= 3:
                     print("🎉 DAY 25 SUCCESS! 🔬")
                     print("You've created a training dataset. Your AI is ready for school!")
                else:
                    print(f"❌ Your dataset is too small. Expected 3 lines, got {len(lines)}.")
        else:
            print("❌ 'training_data.jsonl' was not created.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day25()
