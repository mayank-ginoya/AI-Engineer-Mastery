import sys
import os

def check_day04():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day04_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day04_task.py not found!")
            return

        import day04_task as student_code
        
        # Check list
        if "Rocket" in student_code.gadgets and len(student_code.gadgets) >= 4:
            # Check dict
            if student_code.bot_profile.get("battery_level") == 100:
                print("🎉 DAY 4 SUCCESS! 🗃️")
                print("You can now organize data like a master librarian.")
            else:
                print("❌ Battery level was not updated to 100.")
        else:
            print("❌ 'Rocket' was not added to the gadgets list.")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    check_day04()
