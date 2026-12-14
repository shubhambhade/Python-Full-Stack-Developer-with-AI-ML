data =  '\nall students are clever'
f = open("abc.txt",'w')
f.write(data)

with open('abc.txt','r+') as f:
    text = f.read()
    print(text)
    print('before seek cursor position : ',f.tell())
    f.seek(17)
    print('after seek cursor position :', f.tell())
