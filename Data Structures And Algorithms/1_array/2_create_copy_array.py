from array import*
arr = array('i',[1,2,3,4,5,6])
copied_array = array(arr.typecode,[ele for ele in arr])
#print the copy array element 
for i in range(0,len(copied_array)):
    print(copied_array[i],end=' ')
