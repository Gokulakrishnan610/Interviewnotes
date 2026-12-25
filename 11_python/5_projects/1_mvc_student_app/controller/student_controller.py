# CONTROLLER: the brain in the middle.
# Asks the view for input, checks it, calls the DAO, and tells the view what to show.
class StudentController:

    def __init__(self, view, dao):
        self.view = view
        self.dao = dao

    def start(self):
        while True:
            choice = self.view.show_menu()
            if choice == 1:
                self.add_student()
            elif choice == 2:
                self.view_all_students()
            elif choice == 3:
                self.search_student()
            elif choice == 4:
                self.update_student()
            elif choice == 5:
                self.delete_student()
            elif choice == 6:
                self.view.show_message("Bye!")
                break
            else:
                self.view.show_message("Invalid choice. Try again.")

    def is_valid(self, s):
        if s.name == "" or s.email == "":
            self.view.show_message("Name and email are required.")
            return False
        if s.age <= 0:
            self.view.show_message("Age must be positive.")
            return False
        return True

    def add_student(self):
        s = self.view.read_student()
        if not self.is_valid(s):
            return
        if self.dao.add_student(s):
            self.view.show_message(f"Student added with id {s.id}.")
        else:
            self.view.show_message("This email is already used.")

    def view_all_students(self):
        students = self.dao.get_all_students()
        self.view.show_students(students)

    def search_student(self):
        student_id = self.view.read_id()
        s = self.dao.get_student_by_id(student_id)
        if s is None:
            self.view.show_message("No student found.")
        else:
            self.view.show_students([s])

    def update_student(self):
        student_id = self.view.read_id()
        if self.dao.get_student_by_id(student_id) is None:
            self.view.show_message("No student found.")
            return
        s = self.view.read_student()
        s.id = student_id
        if not self.is_valid(s):
            return
        if self.dao.update_student(s):
            self.view.show_message("Student updated.")
        else:
            self.view.show_message("This email is already used.")

    def delete_student(self):
        student_id = self.view.read_id()
        if self.dao.delete_student(student_id):
            self.view.show_message("Student deleted.")
        else:
            self.view.show_message("No student found.")
