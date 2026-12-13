from threading import*
def test():
    print("child thread")
t = Thread(target=test)
t.start()
print("Main thread id number : ", current_thread().ident)
print("Child thread id number : ", t.ident)
