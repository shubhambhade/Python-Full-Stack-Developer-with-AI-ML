from threading import*
print(current_thread().name)
current_thread().name = "python thread"
print(current_thread().name)
