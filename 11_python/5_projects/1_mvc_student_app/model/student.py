# MODEL: one student = one row of the table. Only data, no logic.
class Student:

    def __init__(self, name, email, age, course):
        self.id = None              # the database gives the id later
        self.name = name
        self.email = email
        self.age = age
        self.course = course
