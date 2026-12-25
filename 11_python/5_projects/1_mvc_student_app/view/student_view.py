# VIEW: everything the user sees (print) and types (input).
# No SQL and no decisions here.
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
        return self.read_number("Enter choice: ")

    def read_student(self):
        name = input("Name   : ")
        email = input("Email  : ")
        age = self.read_number("Age    : ")
        course = input("Course : ")
        return Student(name, email, age, course)

    def read_id(self):
        return self.read_number("Enter student id: ")

    def read_number(self, message):
        try:
            return int(input(message))
        except ValueError:              # the user typed letters
            return -1

    def show_students(self, students):
        if len(students) == 0:
            print("No students found.")
            return
        print("ID | NAME | EMAIL | AGE | COURSE")
        for s in students:
            print(s.id, "|", s.name, "|", s.email, "|", s.age, "|", s.course)

    def show_message(self, message):
        print(message)
