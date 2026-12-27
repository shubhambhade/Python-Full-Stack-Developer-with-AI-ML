from dataclasses import dataclass, asdict
@dataclass
class Student:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city
student = Student("Shubham", 23, "Pune")
student_dict = asdict(student)
print(student_dict)