# count the digits in number
from math import*

def count_digits(n):
    num = n
    count = 0
    while num > 0:
        count += 1
        num = num // 10
    return count

def using_logarithm_concept_count_digits(n):
    return int(log10(n)+1)

n = 1234
print("Number of digits in number : ",count_digits(n))
print("Number of digits in number : ",using_logarithm_concept_count_digits(n))