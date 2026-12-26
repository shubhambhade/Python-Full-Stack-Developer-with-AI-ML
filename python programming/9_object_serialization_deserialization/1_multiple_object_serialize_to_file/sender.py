from employee import Employee
import pickle
file = open("emp.ser","wb")

while True:
    eno = int(input("Enter Employee Number : "))
    ename = input("Enter Employee Name : ")
    esal = float(input("Enter Employee Salary : "))
    eaddr = input("Enter Employee Address : ")

    employee = Employee(eno,ename,esal,eaddr)
    pickle.dump(employee, file)

    option = input("do you want to serialize another employee object[yes/no] : ")

    if option.lower() == "no":
        break

print("multiple employee object serialized")
