import pickle

class Employee:
    def __init__(self, eno, ename, esal, eaddr):
        self.eno = eno
        self.ename = ename
        self.esal = esal
        self.eaddr =  eaddr
    def display_employee_information(self):
        print("Employee number : ", self.eno)
        print("Employee name : ", self.ename)
        print("Employee salary : ", self.esal)
        print("Employee address : ", self.eaddr)

employee = Employee(101,"sham",50000,"pune")

#serialization
with open("emp.ser","wb") as file:
    pickle.dump(employee, file)
print("pickling of Employee object completed")

# deserialization 
with open("emp.ser","rb") as file:
    new_object = pickle.load(file)
print("unpickling of employee object completed")

new_object.display_employee_information()


        