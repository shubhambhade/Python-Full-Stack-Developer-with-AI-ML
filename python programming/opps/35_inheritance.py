class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def person_info(self):
        print("Name of person : ",self.name)
        print("Age of person : ",self.age)
    def eat_drink(self):
        print("Eat briyani and drink beer")

class Employee(Person):
    def __init__(self, name, age,eno,esal):
        super().__init__(name, age)
        self.eno = eno
        self.esal = esal
    def work(self):
        print("coding python programs")
    def emp_info(self):
        super().person_info()
        print("employement number : ",self.eno)
        print("employee salary : ",self.esal)
        super().eat_drink()
        self.work()
employee = Employee("sham",23,1001,50000)
employee.emp_info()
