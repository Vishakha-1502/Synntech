import json
import os

FILE_NAME = "students.json"


# Load student data from JSON file
def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                return json.load(file)
            except:
                return []
    return []


# Save student data to JSON file
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Add student
def add_student():
    students = load_students()

    roll_no = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    student = {
        "Roll No": roll_no,
        "Name": name,
        "Age": age,
        "Course": course
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


# View students
def view_students():
    students = load_students()

    if not students:
        print("No student records found.")
        return

    print("\nStudent Records")
    print("-" * 40)

    for student in students:
        print(f"Roll No : {student['Roll No']}")
        print(f"Name    : {student['Name']}")
        print(f"Age     : {student['Age']}")
        print(f"Course  : {student['Course']}")
        print("-" * 40)


# Update student
def update_student():
    students = load_students()

    roll_no = input("Enter Roll Number to update: ")

    for student in students:
        if student["Roll No"] == roll_no:
            print("Student found!")

            student["Name"] = input("Enter New Name: ")
            student["Age"] = input("Enter New Age: ")
            student["Course"] = input("Enter New Course: ")

            save_students(students)

            print("Student record updated!")
            return

    print("Student not found.")


# Delete student
def delete_student():
    students = load_students()

    roll_no = input("Enter Roll Number to delete: ")

    for student in students:
        if student["Roll No"] == roll_no:
            students.remove(student)
            save_students(students)

            print("Student deleted successfully!")
            return

    print("Student not found.")


# Main menu
def menu():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            update_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")


# Run program
menu()