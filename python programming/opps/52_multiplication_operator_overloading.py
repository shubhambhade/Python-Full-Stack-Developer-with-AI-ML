class Employee:
    def __init__(self,name, salary_per_day):
        self.name = name
        self.salary_per_day = salary_per_day
    def __mul__(self,other):
        return self.salary_per_day * other.number_of_working_days

class TimeSheet:
    def __init__(self,name,number_of_working_days):
        self.name = name
        self.number_of_working_days = number_of_working_days

    def __mul__(self,other):
            return self.number_of_working_days * other.salary_per_day
        
employee = Employee("sham",2000)
timesheet = TimeSheet("sham",26)
print("This month salary : ",employee*timesheet)
print("This month salary : ",timesheet*employee)