class Test:
    def __init__(self):
        self.__a = 10 #private variable
    def __m1(self): #private method
        print("private method")
    def m2(self):
        print(self.__a)
        self.__m1()
t = Test()
t.m2()
# using name mangling concept we can access private members outside of class.
print(t._Test__a)
t._Test__m1()
