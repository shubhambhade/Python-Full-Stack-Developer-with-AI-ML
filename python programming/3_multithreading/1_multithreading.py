import threading
print("current executing thread : ",threading.current_thread().getName())

def display():
    for i in range(10):
        print("child thread")

t  = threading.Thread(target=display) # creation of Thread object which is responsible to execut display function.
t.start()

for i in range(10):
    print("main thread")