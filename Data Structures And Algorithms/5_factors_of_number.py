#find factors of given numbers

def factor_of_number(num):
    factors = []
    for i in range(1,(num//2)+1):
        if num % i == 0:
            factors.append(i)
    factors.append(num)
    return factors

number = int(input("Enter Number : "))
print(f"Factors of given number {number} : ", factor_of_number(number))
