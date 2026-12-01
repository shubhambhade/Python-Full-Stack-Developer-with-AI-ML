class GrandFather:
    def grand_father_property(self):
        print("Grand Father Property")
class Father(GrandFather):
    def father_property(self):
        print("Father Property")
class Child(Father):
    def child_property(self):
        print("Child Property")
child = Child()
child.grand_father_property()
child.father_property()
child.child_property()