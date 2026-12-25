# Starts the app. Run from this folder:  python3 main.py
from controller.student_controller import StudentController
from dao.db import create_table
from dao.student_dao import StudentDAO
from view.student_view import StudentView

create_table()
view = StudentView()
dao = StudentDAO()
controller = StudentController(view, dao)
controller.start()
