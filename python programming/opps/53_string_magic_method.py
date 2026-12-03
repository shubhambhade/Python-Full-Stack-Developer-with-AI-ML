class Student:
    def __init__(self,name,roll_number,marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def __str__(self):
        # return self.name
        return "Name : {}, Roll No : {} Marks : {}".format(self.name,self.roll_number,self.marks)

s1 = Student("sham",101,78)
s2 = Student("ram",102,88)
print(s1)
print(s2)