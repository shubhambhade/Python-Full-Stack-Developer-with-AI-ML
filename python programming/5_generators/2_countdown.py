import time 
def countdown(num):
    print("countdown starting")
    while num > 0:
        yield num
        num = num - 1
        
values = countdown(5)

for i in values:
    print(i)
    time.sleep(2)
    