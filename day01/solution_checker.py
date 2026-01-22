import sys
import os

def check_day01():
    try:
        # Check if the file exists
        task_file = os.path.join(os.path.dirname(__file__), "day01_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day01_task.py not found in this folder!")
            return

        # Try to import variables from the student's file
        # Using exec to run the file and capture its global variables
        student_globals = {}
        with open(task_file, "r") as f:
            exec(f.read(), student_globals)

        # Checking variables
        name = student_globals.get("agent_name")
        age = student_globals.get("agent_age")
        gadget = student_globals.get("primary_gadget")

        errors = []
        if not name: errors.append("agent_name is empty or missing")
        if not age: errors.append("agent_age is empty or 0")
        if not gadget: errors.append("primary_gadget is empty or missing")

        if errors:
            print("❌ Almost there! Issues found:")
            for e in errors: print(f"  - {e}")
        else:
            print("🎉 DAY 1 SUCCESS! 🌟")
            print(f"Agent {name} is ready for the mission.")
            print("Go to your Dashboard and check off Day 1!")

    except Exception as e:
        print(f"❌ Something went wrong: {e}")

if __name__ == "__main__":
    check_day01()
