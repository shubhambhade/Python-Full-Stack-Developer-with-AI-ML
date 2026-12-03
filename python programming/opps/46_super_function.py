class Person:
    def __init__(self,name,age,height,weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight
    def display(self):
        print("Name : ",self.name)
        print("Age : ",self.age)
        print("Height : ",self.height)
        print("Weight : ",self.weight)

class Student(Person):
    def __init__(self, name, age, height, weight,roll_number, marks):
        super().__init__(name, age, height, weight)
        self.roll_number = roll_number
        self.marks = marks
    def display(self):
        super().display()
        print("Roll Number : ",self.roll_number)
        print("Marks : ", self.marks)

student = Student("sham",23,"172cm","68kg",101,98)
student.display()
    