# VIEW: everything the user SEES (print) and TYPES (input) is here.
# No SQL and no business rules here.
from model.student import Student


class StudentView:

    def show_menu(self):
        print()
        print("===== Student Management =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        return self.read_int("Enter choice: ")

    def read_student_details(self):
        name = input("Name   : ").strip()
        email = input("Email  : ").strip()
        age = self.read_int("Age    : ")
        course = input("Course : ").strip()
        return Student(name, email, age, course)

    def read_id(self):
        return self.read_int("Enter student id: ")

    def show_students(self, students):
        if not students:
            print("No students found.")
            return
        print(f"{'ID':<5}{'NAME':<15}{'EMAIL':<22}{'AGE':<5}{'COURSE'}")
        for s in students:
            self.show_student(s)

    def show_student(self, s):
        print(f"{s.id:<5}{s.name:<15}{s.email:<22}{s.age:<5}{s.course}")

    def show_message(self, msg):
        print(msg)

    @staticmethod
    def read_int(prompt):
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:             # "abc" -> -1 instead of crashing
            return -1
