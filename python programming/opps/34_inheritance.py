class Parent:
    a = 10
    def __init__(self):
        print("parent class constructor")
        self.b = 20
    def m1(self):
        print("parent instance method")
    @classmethod
    def m2(cls):
        print("parent class class method")
    @staticmethod
    def m3():
        print("parent class static method")

class Child(Parent):
    pass

child  = Child()
child.m1()
child.m2()
child.m3()
print(child.a)
print(child.b)
