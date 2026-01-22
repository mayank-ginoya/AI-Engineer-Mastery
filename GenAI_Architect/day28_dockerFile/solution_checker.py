import sys
import os

def check_day28():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day28_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day28_task.py not found!")
            return

        import day28_task
        
        # Check if Dockerfile exists
        dockerfile = os.path.join(os.path.dirname(__file__), "Dockerfile")
        if os.path.exists(dockerfile):
            with open(dockerfile, "r") as f:
                content = f.read()
                if "FROM python" in content and "CMD" in content:
                    print("🎉 DAY 28 SUCCESS! 🚀🌍")
                    print("Your deployment blueprint is perfect. The world is waiting for your AI!")
                    print("MASTER BADGE UNLOCKED: 🤖 GENAI ARCHITECT")
                else:
                    print("❌ Dockerfile is missing key instructions (FROM or CMD).")
        else:
            print("❌ 'Dockerfile' was not created.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day28()
