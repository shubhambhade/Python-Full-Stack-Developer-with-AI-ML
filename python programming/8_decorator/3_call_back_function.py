def get_sentence():
    return "python programming"

def split_fucntion(func):
    sentence =  func()
    return sentence.split()

result = split_fucntion(get_sentence)
print(result)