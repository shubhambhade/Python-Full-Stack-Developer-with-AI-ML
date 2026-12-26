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