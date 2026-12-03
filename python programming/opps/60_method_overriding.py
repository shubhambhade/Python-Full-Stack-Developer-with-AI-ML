class parent:
    def property(self):
        print("land+gold+cash")
class Child(parent):
    def property(self):
        print("my property")
Child = Child()
Child.property()