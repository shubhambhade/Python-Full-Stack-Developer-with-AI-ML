try:
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    print(a/b)
except ZeroDivisionError as msg:
    print("the type of exception : ",type(msg))
    print("the type of exception : ",msg.__class__)
    print("the exception class name : ",msg.__class__.__name__)
    print("description of exception : ", msg)
