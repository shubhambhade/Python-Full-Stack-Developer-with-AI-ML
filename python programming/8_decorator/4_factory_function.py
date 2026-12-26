def outer_function():
    message = "python programming"

    def inner_function():
        result = message.split()
        return result # inner remembers "message"
    return inner_function # return the inner function

result = outer_function()
print(result())
