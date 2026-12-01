class Car:
    def __init__(self,name, model, color):
        self.name = name
        self.model = model
        self.color = color 
    def get_information_about_car(self):
        print('Car Name : {}\n Car Model : {} \n Car Color : {}'.format(self.name,self.model,self.color))

class Employee:
    def __init__(self,ename,eno,car):
        self.ename = ename
        self.eno = eno
        self.car = car
    def emp_info(self):
        print("Employee Name : ",self.ename)
        print("Employee Number : ",self.eno)
        print("Employee Cra info")
        self.car.get_information_about_car()

car = Car("bmw","2.5bm","red")
emp = Employee("sham",102,car)
emp.emp_info()