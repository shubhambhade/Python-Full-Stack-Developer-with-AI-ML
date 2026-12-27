class Student:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city
student = Student("Shubham", 23, "Pune")
student_dict = student.__dict__
print(student_dict)
print(type(student_dict))
s_dict = vars(student)
print(s_dict)