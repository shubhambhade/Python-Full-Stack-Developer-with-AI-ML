try:
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    print(a/b)
except ZeroDivisionError:
    print("ZeroDivisionError : cannot devide by zero")
except:
    print("Default except block : provide only int values only")