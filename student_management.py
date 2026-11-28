
import json
import os

FILE_NAME = "students.json"
students = []


# TASK 1: Reusable student logic

def calculate_average(student):
    return sum(student["marks"]) / len(student["marks"])


def get_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def validate_marks(marks):
    return (
        len(marks) > 0
        and all(0 <= mark <= 100 for mark in marks)
    )


# Save records
def save_students():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(students, file, indent=4)
    except OSError:
        print("Error saving records!")


# Load records
def load_students():
    global students

    if not os.path.exists(FILE_NAME):
        students = []
        return

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        if isinstance(data, list):
            students = data
        else:
            students = []

    except (json.JSONDecodeError, OSError):
        students = []
        print("Empty or invalid file. Starting with no records.")


# Add student
def add_student():
    student_id = input("Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if get_student(student_id):
        print("Duplicate Student ID! Try another ID.")
        return

    name = input("Student Name: ").strip()
    department = input("Department: ").strip()

    if not name or not department:
        print("Name and department cannot be empty.")
        return

    try:
        marks = [
            float(x.strip())
            for x in input("Marks (comma separated): ").split(",")
        ]

        attendance = float(input("Attendance: "))

        if not validate_marks(marks):
            print("Invalid marks! Enter marks between 0 and 100.")
            return

        if not 0 <= attendance <= 100:
            print("Invalid attendance!")
            return

    except ValueError:
        print("Please enter valid numbers.")
        return

    student = {
        "id": student_id,
        "name": name,
        "department": department,
        "marks": marks,
        "attendance": attendance
    }

    students.append(student)
    save_students()

    print("Student added successfully!")


# View students
def view_students():
    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nID:", student["id"])
        print("Name:", student["name"])
        print("Department:", student["department"])
        print("Average:", round(calculate_average(student), 1))
        print("Attendance:", student["attendance"], "%")


# Search student
def search_student():
    student_id = input("Enter Student ID: ").strip()
    student = get_student(student_id)

    if student is None:
        print("Student not found.")
        return

    print("\nStudent Found")
    print("ID:", student["id"])
    print("Name:", student["name"])
    print("Department:", student["department"])
    print("Average:", round(calculate_average(student), 1))
    print("Attendance:", student["attendance"], "%")


# Update student
def update_student():
    student_id = input("Enter Student ID: ").strip()
    student = get_student(student_id)

    if student is None:
        print("Student not found.")
        return

    print("1. Update Name")
    print("2. Update Department")
    print("3. Update Marks")
    print("4. Update Attendance")

    choice = input("Choose option: ")

    if choice == "1":
        name = input("New Name: ").strip()
        if name:
            student["name"] = name
        else:
            print("Name cannot be empty.")
            return

    elif choice == "2":
        department = input("New Department: ").strip()
        if department:
            student["department"] = department
        else:
            print("Department cannot be empty.")
            return

    elif choice == "3":
        try:
            marks = [
                float(x.strip())
                for x in input("New Marks: ").split(",")
            ]

            if not validate_marks(marks):
                print("Invalid marks.")
                return

            student["marks"] = marks

        except ValueError:
            print("Invalid marks.")
            return

    elif choice == "4":
        try:
            attendance = float(input("New Attendance: "))

            if not 0 <= attendance <= 100:
                print("Invalid attendance.")
                return

            student["attendance"] = attendance

        except ValueError:
            print("Invalid attendance.")
            return

    else:
        print("Invalid choice.")
        return

    save_students()
    print("Student updated successfully!")


# Delete student
def delete_student():
    student_id = input("Enter Student ID: ").strip()
    student = get_student(student_id)

    if student is None:
        print("Student not found.")
        return

    students.remove(student)
    save_students()

    print("Student deleted successfully!")


# TASK 1: Performance report
def performance_report():
    if not students:
        print("No records available.")
        return

    print("\n--- Performance Report ---")

    for student in students:
        average = calculate_average(student)
        result = "PASS" if average >= 40 else "FAIL"

        print(student["name"], "-", round(average, 1), "-", result)

    top = max(students, key=calculate_average)

    class_average = sum(
        calculate_average(s) for s in students
    ) / len(students)

    print("\nTop Performer:", top["name"])
    print("Class Average:", round(class_average, 1))


# Main menu
def main():
    load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Performance Report")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            performance_report()
        elif choice == "7":
            save_students()
            print("Records saved. Goodbye!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
