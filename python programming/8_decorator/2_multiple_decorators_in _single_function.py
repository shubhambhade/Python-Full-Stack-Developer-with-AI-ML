def deorator_function1(fun):
    def wrapper():
        print("decorator function - 1")
        fun()
    return wrapper

def deorator_function2(fun):
    def wrapper():
        print("decorator function - 2")
        fun()
    return wrapper

@deorator_function1
@deorator_function2
def existing_function():
    print("simple function")

existing_function()