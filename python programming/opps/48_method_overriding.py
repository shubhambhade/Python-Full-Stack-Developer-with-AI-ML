class Parent:
    def marry(self):
        print("Prdhnya")

class Child(Parent):
    def marry(self):
        print("Radhika")

child = Child()
child.marry()