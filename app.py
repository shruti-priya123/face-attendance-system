import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from attendance_app.register import register_person
from attendance_app.recognize import run_recognition

def main():
    while True:
        print("\n=== Face Attendance System ===")
        print("1. Register a person")
        print("2. Mark Attendance")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            if name:
                register_person(name)
        elif choice == "2":
            run_recognition()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("[WARN] Invalid option.")

if __name__ == "__main__":
    main()
