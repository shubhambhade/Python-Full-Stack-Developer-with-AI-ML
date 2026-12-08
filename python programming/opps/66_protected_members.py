class Parent:
    def __init__(self):
        self._a = 10
    def _m1(self):
        print("protected member")
    def m2(self):
        print("parent class")
        print(self._a)
        self._m1()

class Child(Parent):
    def m3(self):
        print("child class")
        print(self._a)
        self._m1()

child = Child()
child.m2()
print()
child.m3()