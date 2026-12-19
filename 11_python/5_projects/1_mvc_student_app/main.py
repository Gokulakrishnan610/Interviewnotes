# Entry point: only CREATES the objects and CONNECTS them. No logic here.
# Run from this folder:  python3 main.py
from controller.student_controller import StudentController
from dao.db import create_tables
from dao.student_dao import StudentDAO
from view.student_view import StudentView


def main():
    create_tables()
    controller = StudentController(StudentView(), StudentDAO())
    controller.start()


if __name__ == "__main__":
    main()
