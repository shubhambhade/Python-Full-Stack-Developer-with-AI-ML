import os
try:
    print("try block")
    os._exit(0)
except:
    print("except block")
finally:
    print("finally block")

