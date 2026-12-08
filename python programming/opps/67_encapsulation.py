class Student:
    def __init__(self,name,rollno,age):
        self.name = name
        self._rollno = rollno
        self.__age = age
    def __display(self):
        print("Name : ",self.name)
        print("Roll No : ",self._rollno)
        print("Age : ",self.__age)
    def displayPrivateData(self):
        self.__display()
    def get_age(self):
        return self.__age
    def set_age(self,age):
        self.__age = age

class Branch(Student):
    def show(self):
        print("My roll no is : ",self._rollno)

s = Student("sham",101,23)
s.displayPrivateData()
print(s.get_age())
s.set_age(54)
print(s.get_age())