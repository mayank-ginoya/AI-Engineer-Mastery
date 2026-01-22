import sys
import os

def check_day19():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day19_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day19_task.py not found!")
            return

        import day19_task as student_code
        
        # Check if they used the distance function correctly
        if student_code.dist_king_queen < 0.1:
            if student_code.dist_king_apple > 1.0:
                print("🎉 DAY 19 SUCCESS! 📚")
                print("You've mastered the concept of Embeddings. You're teaching AI to feel meaning!")
            else:
                print("❌ Distance calculation seems off for King -> Apple.")
        else:
            print("❌ Distance calculation seems off for King -> Queen.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day19()
