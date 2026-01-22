import sys
import os

def check_day18():
    try:
        task_file = os.path.join(os.path.dirname(__file__), "day18_task.py")
        if not os.path.exists(task_file):
            print("❌ Error: day18_task.py not found!")
            return

        import day18_task as student_code
        import torchvision.models as models
        
        # Check if they loaded a model
        if isinstance(student_code.resnet, models.ResNet):
            print("🎉 DAY 18 SUCCESS! ✨")
            print("You've successfully borrowed a million-dollar brain for your project!")
        else:
            print("❌ ResNet18 was not loaded correctly.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_day18()
