#global variables
a = 10
b = 20

def m1():
    #local variables 
    x = 34
    y = 23
    global p  
    p = 90
    global q 
    q = 80 
    sub = y - x
    sum = a + b
    print("Sum : ",sum)
    print("Sub : ",sub)

def m2():
    a = 500
    b = 100
    mul = globals()['a'] * globals()['b']
    print("Product : ", mul)
    sub = p - q
    print("Sub : ",sub)
    print("div : ", a//b)

m1()
print()
m2()