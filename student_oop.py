
import json
import os


# Student Class
class Student:
    def __init__(self, student_id, name, department,
                 marks, attendance, status="Active"):

        if not student_id or not name or not department:
            raise ValueError("Student details cannot be empty.")

        if not marks or any(m < 0 or m > 100 for m in marks):
            raise ValueError("Marks must be between 0 and 100.")

        if not 0 <= attendance <= 100:
            raise ValueError("Attendance must be between 0 and 100.")

        self.student_id = student_id
        self.name = name
        self.department = department
        self.marks = marks
        self.attendance = attendance
        self.status = status

    def calculate_average(self):
        return sum(self.marks) / len(self.marks)

    def update_details(self, name=None, department=None,
                       marks=None, attendance=None):

        if name is not None:
            if not name.strip():
                raise ValueError("Name cannot be empty.")
            self.name = name

        if department is not None:
            if not department.strip():
                raise ValueError("Department cannot be empty.")
            self.department = department

        if marks is not None:
            if not marks or any(m < 0 or m > 100 for m in marks):
                raise ValueError("Invalid marks.")
            self.marks = marks

        if attendance is not None:
            if not 0 <= attendance <= 100:
                raise ValueError("Invalid attendance.")
            self.attendance = attendance

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "department": self.department,
            "marks": self.marks,
            "attendance": self.attendance,
            "status": self.status
        }


# File Manager Class
class FileManager:
    FILE_NAME = "students.json"

    @staticmethod
    def save_data(students):
        try:
            data = [student.to_dict() for student in students]

            with open(FileManager.FILE_NAME, "w") as file:
                json.dump(data, file, indent=4)

        except OSError as error:
            print("File saving error:", error)

    @staticmethod
    def load_data():
        if not os.path.exists(FileManager.FILE_NAME):
            return []

        try:
            with open(FileManager.FILE_NAME, "r") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("Invalid student data format.")

            students = []

            for item in data:
                if not isinstance(item, dict):
                    raise ValueError("Invalid student record.")

                student = Student(
                    item["id"],
                    item["name"],
                    item["department"],
                    item["marks"],
                    item["attendance"],
                    item.get("status", "Active")
                )

                students.append(student)

            return students

        except (json.JSONDecodeError, OSError,
                ValueError, KeyError, TypeError) as error:

            print("Loading error:", error)
            return []


# Student Manager Class
class StudentManager:
    def __init__(self):
        self.students = FileManager.load_data()

    def add_student(self, student):
        if self.search_student(student.student_id):
            raise ValueError("Duplicate Student ID!")

        self.students.append(student)
        self.save()

    def search_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def view_students(self):
        if not self.students:
            print("No student records found.")
            return

        for student in self.students:
            print(
                student.student_id,
                "|", student.name,
                "|", student.department
            )

    def update_student(self, student_id, **details):
        student = self.search_student(student_id)

        if student is None:
            raise ValueError("Student not found.")

        student.update_details(**details)
        self.save()

    def delete_student(self, student_id):
        student = self.search_student(student_id)

        if student is None:
            raise ValueError("Student not found.")

        self.students.remove(student)
        self.save()

    def save(self):
        FileManager.save_data(self.students)


# Report Generator Class
class ReportGenerator:

    @staticmethod
    def generate_report(student):
        average = student.calculate_average()

        if average >= 75:
            performance = "Good"
        elif average >= 60:
            performance = "Average"
        elif average >= 40:
            performance = "Needs Improvement"
        else:
            performance = "Poor"

        print("\n-------- Student Report --------")
        print(student.student_id, "|",
              student.name, "|", student.department)
        print("Average:", round(average, 1), "%")
        print("Attendance:", student.attendance, "%")
        print("Status:", student.status)
        print("Performance:", performance)

    @staticmethod
    def class_report(students):
        if not students:
            print("No records available.")
            return

        average = sum(
            s.calculate_average() for s in students
        ) / len(students)

        top = max(students, key=lambda s: s.calculate_average())

        print("\n-------- Class Report --------")
        print("Total Students:", len(students))
        print("Class Average:", round(average, 1))
        print("Top Performer:", top.name)


# Main Application
def main():
    manager = StudentManager()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Student Performance Report")
        print("7. Class Report")
        print("8. Exit")
        print("9. Search Country Information")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                student_id = input("Student ID: ").strip()
                name = input("Name: ").strip()
                department = input("Department: ").strip()

                marks = [
                    float(x.strip())
                    for x in input("Marks: ").split(",")
                ]

                attendance = float(input("Attendance: "))

                student = Student(
                    student_id, name, department,
                    marks, attendance
                )

                manager.add_student(student)
                print("Student added successfully!")

            elif choice == "2":
                manager.view_students()

            elif choice == "3":
                student_id = input("Enter Student ID: ").strip()
                student = manager.search_student(student_id)

                if student:
                    ReportGenerator.generate_report(student)
                else:
                    print("Student not found.")

            elif choice == "4":
                student_id = input("Enter Student ID: ").strip()

                print("1. Update Name")
                print("2. Update Department")
                print("3. Update Marks")
                print("4. Update Attendance")

                option = input("Choose field: ")

                if option == "1":
                    manager.update_student(
                        student_id,
                        name=input("New Name: ").strip()
                    )
                elif option == "2":
                    manager.update_student(
                        student_id,
                        department=input("New Department: ").strip()
                    )
                elif option == "3":
                    marks = [
                        float(x.strip())
                        for x in input("New Marks: ").split(",")
                    ]
                    manager.update_student(student_id, marks=marks)
                elif option == "4":
                    attendance = float(input("New Attendance: "))
                    manager.update_student(
                        student_id, attendance=attendance
                    )
                else:
                    print("Invalid option.")
                    continue

                print("Student updated successfully!")

            elif choice == "5":
                student_id = input("Enter Student ID: ").strip()
                manager.delete_student(student_id)
                print("Student deleted successfully!")

            elif choice == "6":
                student_id = input("Enter Student ID: ").strip()
                student = manager.search_student(student_id)

                if student:
                    ReportGenerator.generate_report(student)
                else:
                    print("Student not found.")

            elif choice == "7":
                ReportGenerator.class_report(manager.students)

            elif choice == "8":
                manager.save()
                print("Records saved. Goodbye!")
                elif choice == "9":
    country = input("Enter country name: ")
    CountryAPI.search_country(country)
                break

            else:
                print("Invalid menu option!")

        except ValueError as error:
            print("Error:", error)

        except (TypeError, AttributeError) as error:
            print("Invalid operation:", error)


if __name__ == "__main__":
    main()
    
# Country API Integration

import urllib.request
import urllib.parse
import urllib.error
import json


class CountryAPI:

    BASE_URL = "https://restcountries.com/v3.1/name/"

    @staticmethod
    def search_country(country_name):

        if not country_name.strip():
            print("Country name cannot be empty.")
            return

        url = (
            CountryAPI.BASE_URL
            + urllib.parse.quote(country_name.strip())
            + "?fields=name,capital,population,region,currencies"
        )

        try:
            request = urllib.request.Request(
                url,
                headers={"User-Agent": "StudentManagementSystem/1.0"}
            )

            with urllib.request.urlopen(request, timeout=10) as response:
                data = json.loads(response.read().decode("utf-8"))

            if not isinstance(data, list) or not data:
                print("No matching country found.")
                return

            country = data[0]

            if not isinstance(country, dict):
                print("Invalid API response.")
                return

            name = country.get("name", {}).get("common", "N/A")
            capital = country.get("capital", ["N/A"])
            population = country.get("population", "N/A")
            region = country.get("region", "N/A")
            currencies = country.get("currencies", {})

            if isinstance(capital, list):
                capital = ", ".join(capital) if capital else "N/A"

            if isinstance(population, int):
                population = f"{population:,}"

            currency_list = []

            if isinstance(currencies, dict):
                for code, details in currencies.items():
                    if isinstance(details, dict):
                        currency_list.append(code)

            currency = ", ".join(currency_list) if currency_list else "N/A"

            print("\n====== COUNTRY INFORMATION ======")
            print("Name:", name)
            print("Capital:", capital)
            print("Population:", population)
            print("Region:", region)
            print("Currency:", currency)
            print("=================================")

        except urllib.error.HTTPError as error:
            if error.code == 404:
                print("No matching country found.")
            else:
                print("API unavailable. HTTP Error:", error.code)

        except urllib.error.URLError:
            print("Network error. Check your internet connection.")

        except (json.JSONDecodeError, UnicodeDecodeError):
            print("Invalid API response.")

        except (KeyError, AttributeError, TypeError):
            print("Unexpected API data format.")

        except TimeoutError:
            print("API request timed out.")

        except Exception as error:
            print("Unexpected error:", error)

