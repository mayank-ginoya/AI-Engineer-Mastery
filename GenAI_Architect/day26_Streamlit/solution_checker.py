import sys
import os

def check_day26():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day26_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day26_task.py not found!")
            return

        with open(task_file, "r") as f:
            content = f.read()
        
        passed = True
        if "import streamlit as st" not in content:
            print("❌ Missing streamlit import!")
            passed = False
        if "st.title" not in content or "st.button" not in content:
            print("❌ Missing basic UI components (title or button)!")
            passed = False
        
        if passed:
            print("🎉 DAY 26 SUCCESS! 💻✨")
            print("You're a frontend engineer for AI now. Time to make it look pretty!")
        else:
            print("❌ Check your Streamlit code!")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day26()
