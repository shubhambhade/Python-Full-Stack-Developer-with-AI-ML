class Parent:
    a = 10
    def __init__(self):
        print("Parent constructor")
    def m1(self):
        print("Parent instance method")
    @classmethod
    def m2(cls):
        print("Parent class method")
    @staticmethod
    def m3():
        print("Parent static method")

class Child(Parent):
    def __init__(self):
        print("child constructor")
    def method1(self):
        print(super().a)
        super().m1()
        super().m2()
        super().m3()
        super().__init__()
child = Child()
child.method1()
