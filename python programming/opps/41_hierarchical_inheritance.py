class Parent:
    def parent_method(self):
        print("Parent method")
class Child1(Parent):
    def child1_method(self):
        print("child1 method")
class Child2(Parent):
    def child2_method(self):
        print("child2 method")
class Child3(Parent):
    def child3_method(self):
        print("child3 method")

c1 = Child1()
c1.parent_method()
c1.child1_method()
print()
c2 = Child2()
c2.parent_method()
c2.child2_method()
print()
c3 = Child3()
c3.parent_method()
c3.child3_method()
