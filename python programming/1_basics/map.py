def double(n):
    return n*2
arr = [10,20,30]

new_arr_with_double = list(map(double,arr))

squares = list(map(lambda n: n*n,arr))

print("dobles : " ,new_arr_with_double)
print("squares : ",squares)
