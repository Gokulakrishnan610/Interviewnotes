# CONTROLLER: the brain in the middle.
# 1. asks the View for input  2. validates it  3. calls the DAO  4. tells the View what to show
# It never writes SQL and never calls print() directly.


class StudentController:

    def __init__(self, view, dao):         # dependency injection: given, not created here
        self.view = view
        self.dao = dao

    def start(self):
        actions = {                         # a dict of methods instead of a long if-elif
            1: self.add_student,
            2: self.view_all_students,
            3: self.search_student,
            4: self.update_student,
            5: self.delete_student,
        }
        while True:
            choice = self.view.show_menu()
            if choice == 6:
                self.view.show_message("Bye!")
                break
            action = actions.get(choice)
            if action:
                action()
            else:
                self.view.show_message("Invalid choice. Try again.")

    def _valid(self, s):
        if not s.name or not s.email:
            self.view.show_message("Name and email are required.")
            return False
        if s.age <= 0:
            self.view.show_message("Age must be positive.")
            return False
        return True

    def add_student(self):
        s = self.view.read_student_details()
        if not self._valid(s):
            return
        if self.dao.add_student(s):
            self.view.show_message(f"Student added with id {s.id}.")
        else:
            self.view.show_message("Could not add student.")

    def view_all_students(self):
        self.view.show_students(self.dao.get_all_students())

    def search_student(self):
        sid = self.view.read_id()
        s = self.dao.get_student_by_id(sid)
        if s is None:
            self.view.show_message(f"No student found with id {sid}")
        else:
            self.view.show_students([s])

    def update_student(self):
        sid = self.view.read_id()
        if self.dao.get_student_by_id(sid) is None:
            self.view.show_message(f"No student found with id {sid}")
            return
        self.view.show_message("Enter new details:")
        s = self.view.read_student_details()
        s.id = sid
        if not self._valid(s):
            return
        if self.dao.update_student(s):
            self.view.show_message("Student updated successfully.")
        else:
            self.view.show_message("Could not update student.")

    def delete_student(self):
        sid = self.view.read_id()
        if self.dao.delete_student(sid):
            self.view.show_message("Student deleted successfully.")
        else:
            self.view.show_message(f"No student found with id {sid}")
