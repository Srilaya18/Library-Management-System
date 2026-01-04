# Library Management System - Student Registration

students = {}   # dictionary to store student data

def register_student():
    print("\n--- Student Registration ---")
    
    student_id = input("Enter Student ID: ")

    if student_id in students:
        print("❌ Student ID already exists!")
        return

    name = input("Enter Student Name: ")
    department = input("Enter Department: ")
    year = input("Enter Year: ")

    students[student_id] = {
        "Name": name,
        "Department": department,
        "Year": year
    }

    print("✅ Student registered successfully!")


def display_students():
    print("\n--- Registered Students ---")
    
    if not students:
        print("No students registered.")
        return

    for sid, info in students.items():
        print(f"\nStudent ID: {sid}")
        print(f"Name      : {info['Name']}")
        print(f"Department: {info['Department']}")
        print(f"Year      : {info['Year']}")


def main():
    while True:
        print("\n=== Library Management System ===")
        print("1. Register Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            print("👋 Exiting system...")
            break
        else:
            print("❌ Invalid choice, try again!")


main()