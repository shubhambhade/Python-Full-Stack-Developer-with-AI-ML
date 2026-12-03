class Test:
    def m1(self,a=None,b=None,c=None):
        if a is not None and b is not None and c is not None:
            print("3-arg method")
        elif a is not None and b is not None:
            print("2-arg method")
        elif a is not None:
            print("1-arg method")
        else:
            print("no-arg method")
            
test  = Test()
test.m1()
test.m1(1)
test.m1(1,2)
test.m1(1,2,3)
