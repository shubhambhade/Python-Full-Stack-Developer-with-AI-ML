from threading import *
class Test:
    def m1(self):
        for _ in range(10):
            print("Child thread")
test = Test()
thread = Thread(target=test.m1)
thread.start()
for i in range(10):
    print("Main Thread")
