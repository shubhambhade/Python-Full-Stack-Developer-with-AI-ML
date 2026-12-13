
def fibonacci_numbers(num):
    a = 0
    b = 1
    for i in range(1,num):
        yield a 
        b = a + b
        a = b

num = int(input("how many fibonacci number you want generate : "))
gen = fibonacci_numbers(num)
for num in gen:
    print(num)
