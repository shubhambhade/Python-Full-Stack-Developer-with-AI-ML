class Parent:
    def parent_method(self):
        print("parent method")
class Child(Parent):
    def child_method(self):
        print("child method")

child = Child()
child.parent_method()
child.child_method()
