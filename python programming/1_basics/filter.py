arr = [1,2,3,4,5,6,7,8,9,10]

def even(n):
    return n % 2 == 0

even_numbers = list(filter(even,arr))

odd_numbers = list(filter(lambda n : n % 2 != 0, arr))

print("Even numbers : ", even_numbers)
print("odd numbers : ", odd_numbers)