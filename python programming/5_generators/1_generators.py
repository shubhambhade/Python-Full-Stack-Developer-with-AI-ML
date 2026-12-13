def mygen():
    yield 10
    yield 20
    yield 30

number  = mygen()
print(next(number))
print(next(number))
print(next(number))
print(type(number))
