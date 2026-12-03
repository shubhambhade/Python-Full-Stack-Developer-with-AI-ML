class Test:
    def __init__(self,*args):
        print("variable number of argument constructor")
t = Test()
t = Test(10,20,30,40,50,60)