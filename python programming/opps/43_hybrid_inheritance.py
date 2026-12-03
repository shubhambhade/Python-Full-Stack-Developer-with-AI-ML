class A : 
    def m1(self):
        print("A class method")
class B(A) : pass
class C(A) : pass
class D(B,C) : pass
print(A.mro())
print(B.mro())
print(C.mro())
print(D.mro())
print()
d = D()
d.m1()