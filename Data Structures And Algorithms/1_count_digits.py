# counts digits in number
from math import *

def digit_count(n):
    num = n
    count = 0 
    while num > 0:
        last_digit = num % 10
        print(last_digit,end="")
        count += 1 
        num = num // 10
    print("\ndigits in number : ", count)
    
def using_logarithm_concept_count_digits(n):
    return int(log10(n)+1)

n = 1258
digit_count(n)
print("Digits count : ", using_logarithm_concept_count_digits(n))
