import array as a
#create array
arr = a.array('i',[1,2,3,4,5,6])
#print array values 
for i in range(0, len(arr)):
    print(arr[i],end=" ")
print()
# another way to print array values
for ele in arr:
    print(ele, end=" ")
print()
print("Type Code of array : ", arr.typecode)
print()
#reverse the array
arr.reverse()
for ele in arr:
    print(ele, end=" ")