# wap to find sum of even ,odd and div by 3 numbers.

# Normal function
def find(sum):
    even_sum = 0
    odd_sum = 0
    div3_sum = 0
    for i in l:
        if i % 2 == 0:
            even_sum += i
        elif i % 2 != 0:
            odd_sum += i
        elif i % 3 == 0:
            div3_sum += 0
    return even_sum,odd_sum,div3_sum

# higher order function
def return_sum(func,arr):
    result = 0
    for i in arr:
        if func(i):
            result += i
    return result

l = [1,2,3,4,5,6,7,8,9,10]
x = lambda x : x % 2 == 0
y = lambda x : x % 2 != 0
z = lambda x : x % 3 == 0

print(return_sum(x,l))
print(return_sum(y,l))
print(return_sum(z,l))
