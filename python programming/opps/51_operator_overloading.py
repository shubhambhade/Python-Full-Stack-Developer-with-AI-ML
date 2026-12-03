class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def __gt__(self,other):
        return self.marks > other.marks
    def __ge__(self,other):
        return self.marks >= other.marks

s1 = Student("Sham",89)
s2 = Student("ram",65)
print(s1>s2)
print(s1<s2)
print(s1>=s2)
print(s1<=s2)
print(s1==s2)
print(s1!=s2)
