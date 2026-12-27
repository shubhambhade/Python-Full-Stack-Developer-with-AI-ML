import jsonpickle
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
#serialize to json string
json_string_directly = jsonpickle.encode(employee, indent=4)
print(type(json_string_directly))
print(json_string_directly)

# deserialize to original object
original_emp_object = jsonpickle.decode(json_string_directly)
original_emp_object.display_employee_information()