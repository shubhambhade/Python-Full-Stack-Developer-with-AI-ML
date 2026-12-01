class Car:
    def __init__(self,name, model, color):
        self.name = name
        self.model = model
        self.color = color 
    def get_information_about_car(self):
        print('Car Name : {}\n Car Model : {} \n Car Color : {}'.format(self.name,self.model,self.color))

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def eat_drink(self):
        print("eating biryani and drinking beer")

class Employee(Person):
    def __init__(self, name, age,eno,salary,car):
        super().__init__(name, age)
        self.eno = eno
        self.salary = salary
        self.car = car 
    def work(self):
        print("coding python programms")
    def employee_info(self):
        print("employee name : ",self.name)
        print("employee age : ",self.age)
        print("employee number : ",self.eno)
        print("employee salary : ",self.salary)
        self.car.get_information_about_car() #emploee using car functionality

car = Car("bmw","bmw2.0","red")
employee = Employee("sham",23,1002,40000,car)
employee.work() #employee using person class functionality
employee.employee_info()