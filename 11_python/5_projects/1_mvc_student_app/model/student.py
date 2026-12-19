# MODEL: one row of the students table, as a Python object.
# @dataclass writes __init__, __repr__ and __eq__ for us.
from dataclasses import dataclass


@dataclass
class Student:
    name: str
    email: str
    age: int
    course: str
    id: int | None = None      # None until the database gives it an id
