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
    print("Registration success")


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


def search_student():
    print("\n--- Search Student ---")
    student_id = input("Enter Student ID to search: ")

    if student_id in students:
        info = students[student_id]
        print("\nStudent Found ✅")
        print(f"Student ID: {student_id}")
        print(f"Name      : {info['Name']}")
        print(f"Department: {info['Department']}")
        print(f"Year      : {info['Year']}")
    else:
        print("❌ Student not found!")


def main():
    while True:
        print("\n=== Library Management System ===")
        print("1. Register Student")
        print("2. View Students")
        print("3. Exit")
        print("4. Search Student")   # NEW OPTION

        choice = input("Enter your choice: ")

        if choice == "1":
            register_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            print("👋 Exiting system...")
            break
        elif choice == "4":
            search_student()
        else:
            print("❌ Invalid choice, try again!")

#added by developer 2

main()