class Cal:
    print("variable length argument method")
    def add(self,*args):
        return sum(args)

calculation = Cal()
print(calculation.add(10))
print(calculation.add(10,20))
print(calculation.add(10,20,30))
print(calculation.add(10,20,30,40))