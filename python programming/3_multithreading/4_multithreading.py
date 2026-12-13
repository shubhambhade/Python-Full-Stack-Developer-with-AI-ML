import time
from threading import*
def doubles(numbers):
    for num in numbers:
        time.sleep(1)
        print(2*num)
def square(numbers):
    for num in numbers:
        time.sleep(1)
        print(num*num)
num = [1,2,3,4,5,6,7]
begintime =  time.time()
t1 = Thread(target = doubles, args =(num,))
t2 = Thread(target=square, args = (num,))
t1.start()
t2.start()
t1.join()
t2.join()
endtime = time.time()
print("The total time to taken : ",endtime-begintime)