class P:
    def __init__(self):
        print("parent class constructor")
    def m1(self):
        print("parent instance method")
    @classmethod
    def m2(cls):
        print("parent class method")
    @staticmethod
    def m3():
        print("parent static method")
class C(P):
    def __init__(self):
        super().__init__()
        super().m1()
        super().m2()
        super().m3()
    def m1(self):
        super().__init__()
        super().m1()
        super().m2()
        super().m3()
    @classmethod
    def m2(cls):
        # we cant call parent constructor and instance method in child class using super()
        # super().__init__()
        # super().m1()
        super().m2()
        super().m3()
        #but we can call indirectly
        super(C,cls).__init__(cls)
        super(C,cls).m1(cls)

    @staticmethod
    def m3():
        super(C,C).m2()
        super(C,C).m3()
c = C()
print()
c.m1()
print()
c.m2()
print()
c.m3()  