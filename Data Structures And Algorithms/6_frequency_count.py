# find frequency of each element

def find_frequency(arr):
    n  = len(arr)
    hash_map = {}
    for i in range(n):
        hash_map[arr[i]] = hash_map.get(arr[i],0)+1
    return hash_map

arr = [5,6,7,1,1,2,3,4,5,6,7,1,1,2,2,4,3,4,3]
print("frequency : ",find_frequency(arr))