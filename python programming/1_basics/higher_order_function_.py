def greet():
    print("good morning")
# higher order function
def display(other_define_func):
    print("simple display function")
    other_define_func()

display(greet)

