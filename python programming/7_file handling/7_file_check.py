import os
file_name = input("enter file name : ")
if os.path.isfile(file_name):
    print("file exists : ",file_name)
    f = open(file_name)
    print(f.read())
else:
    print("file does not exists")