#check number is pallindrome or not

def check_pallindrome_number(n):
    num = n
    result = 0
    while num > 0:
        last_digit = num % 10
        result = (result * 10) + last_digit
        num = num // 10
    return result

n = 1234

if n == check_pallindrome_number(n):
    print("number is pallindrome")
else:
    print("number is not pallindrome")