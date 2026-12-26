
def my_decorator(function):
    print("add new functionalityto existing function")
    def new_functionality_add():
        print("before function")
        function()
        print("after function")
    return new_functionality_add

@my_decorator
def greet():
    print("Good Morning")

greet()


