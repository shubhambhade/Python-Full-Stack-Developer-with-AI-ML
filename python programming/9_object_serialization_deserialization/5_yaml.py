from pyaml import yaml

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

employee_dict = vars(employee)
print(employee_dict)
print()

#convert the python dict object to yaml string
yaml_string = yaml.dump(employee_dict)
print(yaml_string)
print()

#convert the python dict object to yaml file
with open("emp.yaml",'w') as file:
    yaml.dump(employee_dict,file)

# deserialize yaml string to python dict object
original_dict_object = yaml.safe_load(yaml_string)
print(original_dict_object)
print()

#deserialize yaml file to python dict object

with open("emp.yaml","r") as file:
    python_dict_object = yaml.safe_load(yaml_string)

for key, value in python_dict_object.items():
    print(key ," : ", value)
