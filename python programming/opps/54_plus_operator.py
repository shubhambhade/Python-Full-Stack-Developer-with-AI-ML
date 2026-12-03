class Book:
    def __init__(self,pages):
        self.pages =  pages

    def __add__(self,other):
        return Book(self.pages + other.pages)
    
    def __str__(self):
        return "Total number of pages :{} ".format(self.pages)
    
    def __mul__(self, other):
        return Book(self.pages * other.pages)

b1 = Book(100)
b2 = Book(200)
b3 = Book(500)
b4 = Book(900)
print(b1+b2) #300
print(b1+b3)
print(b2+b3)
print(b1+b2+b3+b4)
print(b1*b2)
print(b1*b2*b3)
