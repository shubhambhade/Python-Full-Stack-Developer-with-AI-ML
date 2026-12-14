
f = open('abc.txt','w')
f.write("python programming")
f.write("java programming\n")

l = ["scala","c-sharp","cpp","javascript"]
f.writelines(l)
f.close()