import pickle
file = open("emp.ser","rb")
print("deserialize employee object and print data")
while True:
    try:
        employee = pickle.load(file)
        employee.display_employee_information()
        print()
    except EOFError:
        break
print("Deserialization of all employee objects completed")