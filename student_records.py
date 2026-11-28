
students = [
    {
        "name": "Dass",
        "age": 20,
        "department": "CSE",
        "marks": [78, 85, 72],
        "attendance": 91
    },
    {
        "name": "Chandra",
        "age": 21,
        "department": "CSE",
        "marks": [65, 71, 68],
        "attendance": 84
    },
    {
        "name": "Parvathi",
        "age": 20,
        "department": "ECE",
        "marks": [45, 52, 48],
        "attendance": 72
    }
]


# Calculate average marks
def calculate_average(student):
    return sum(student["marks"]) / len(student["marks"])


# Display all students
def display_students():
    print("\n--- All Students ---")
    for student in students:
        print(student["name"], "-", student["department"],
              "- Average:", round(calculate_average(student), 1),
              "- Attendance:", str(student["attendance"]) + "%")


# Identify pass/fail students
def check_results():
    print("\n--- Student Results ---")
    for student in students:
        if calculate_average(student) >= 40:
            print(student["name"], "- PASS")
        else:
            print(student["name"], "- FAIL")


# Find highest-performing student
def top_performer():
    top = max(students, key=calculate_average)
    print("\n--- Top Performer ---")
    print(top["name"], "- Average:", round(calculate_average(top), 1))


# Filter students by attendance
def filter_attendance():
    print("\n--- Attendance Below 75% ---")
    for student in students:
        if student["attendance"] < 75:
            print(student["name"], "-", str(student["attendance"]) + "%")


# Filter students by marks
def filter_marks():
    print("\n--- Students With Average Marks Above 60 ---")
    for student in students:
        if calculate_average(student) > 60:
            print(student["name"], "-", round(calculate_average(student), 1))


# Display class summary
def class_summary():
    total_students = len(students)

    total_marks = sum(
        calculate_average(student) for student in students
    )

    class_average = total_marks / total_students

    print("\n========== CLASS SUMMARY ==========")
    print("Total Students:", total_students)
    print("Average Class Mark:", round(class_average, 1))


# Main program
display_students()
check_results()
top_performer()
filter_attendance()
filter_marks()
class_summary()
