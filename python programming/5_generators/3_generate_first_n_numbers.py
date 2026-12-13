
def generate_first_n_numbers(num):
    n = 1
    while n <= num:
        yield n
        n = n + 1

for i in generate_first_n_numbers(10):
    print(i)