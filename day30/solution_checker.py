import sys
import os

def check_graduation():
    try:
        graduated_file = os.path.join(os.path.dirname(__file__), "GRADUATED.txt")
        if os.path.exists(graduated_file):
            print("\n🎉🎉🎉 CONGRATULATIONS! 🎉🎉🎉")
            print("You have officially completed the 30-Day AI Engineer Mastery Course.")
            print("You have unlocked the final level of the dashboard.")
            print("\nStay curious. Stay coding. The future is yours!")
        else:
            print("❌ Graduation script hasn't been run yet.")

    except Exception as e:
        print(f"❌ Error during check: {e}")

if __name__ == "__main__":
    check_graduation()
