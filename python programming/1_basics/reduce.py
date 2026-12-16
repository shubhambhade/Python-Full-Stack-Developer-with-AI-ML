from functools import reduce

arr = [10,20,30]

addition = reduce(lambda a,b : a + b, arr)

print("addition : ",addition)