# extract digits from string

def extraction_of_digits(n):
    num = n
    while num > 0:
        last_digit = num % 10
        print(last_digit,end="")
        num = num // 10

n = 1258
extraction_of_digits(n)

