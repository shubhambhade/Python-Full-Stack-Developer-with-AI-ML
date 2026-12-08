try:
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    print(a/b)
except (ZeroDivisionError  , ValueError) as msg:
    print("The raised exception : ",msg.__class__.__name__)
    print("Description of exception : ",msg)
    print("please provide valid input only.....")