class Parent1:
    def parent1_method(self):
        print("Parent1 class method")
class Parent2:
    def parent2_method(self):
        print("Parent2 class method")
class Child(Parent1,Parent2):
    def child_method(self):
        print("child class method")
child = Child()
child.parent1_method()
child.parent2_method()
child.child_method()