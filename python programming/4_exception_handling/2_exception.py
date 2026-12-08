try:
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    print(a/b)
except ZeroDivisionError:
    print("can't devide with zero")
except ValueError:
    print("please provide int values only")