import json
import os

# Student Class
class Student:
    def __init__(self, student_id, name, grade):
        self.id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {"id": self.id, "name": self.name, "grade": self.grade}


# Manager Class
class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = self.load_students()

    def load_students(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r") as file:
            return json.load(file)

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self, student):
        # Check unique ID
        for s in self.students:
            if s["id"] == student.id:
                print("Error: ID already exists!")
                return
        self.students.append(student.to_dict())
        self.save_students()
        print("Student added successfully!")

    def update_student(self, student_id):
        for s in self.students:
            if s["id"] == student_id:
                s["name"] = input("Enter new name: ")
                s["grade"] = input("Enter new grade: ")
                self.save_students()
                print("Student updated!")
                return
        print("Student not found!")

    def delete_student(self, student_id):
        for s in self.students:
            if s["id"] == student_id:
                self.students.remove(s)
                self.save_students()
                print("Student deleted!")
                return
        print("Student not found!")

    def list_students(self):
        if not self.students:
            print("No records found.")
            return
        print("\n--- Student Records ---")
        print("{:<10} {:<20} {:<10}".format("ID", "Name", "Grade"))
        print("-" * 40)
        for s in self.students:
            print("{:<10} {:<20} {:<10}".format(s["id"], s["name"], s["grade"]))


# Main Program
def main():
    manager = StudentManager()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("Enter ID: ")
            name = input("Enter Name: ")
            grade = input("Enter Grade: ")
            student = Student(sid, name, grade)
            manager.add_student(student)

        elif choice == "2":
            sid = input("Enter ID to update: ")
            manager.update_student(sid)

        elif choice == "3":
            sid = input("Enter ID to delete: ")
            manager.delete_student(sid)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")


# Run
main()