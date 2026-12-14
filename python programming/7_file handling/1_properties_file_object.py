f = open('abc.txt','r')

print("file name : ", f.name)
print("file mode : ", f.mode )
print("file closed : ", f.closed)
print("file readable : ", f.readable() )
print("file writable : ", f.writable() )
f.close()
print("file closed : ", f.closed)