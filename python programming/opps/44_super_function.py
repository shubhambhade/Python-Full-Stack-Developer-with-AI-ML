class P:
    def m1(self):
        print("Parent method")

class C(P):
    def m1(self):
        super().m1()
        print("child class method") 
c = C()
c.m1()