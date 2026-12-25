class TooYoungException(Exception):
    def __init__(self, message):
        self.message = message
class TooOldException(Exception):
    def __init__(self, message):
        self.message = message

age = int(input("Enter your age :  "))
if age > 60:
    raise TooOldException("your age already crossed, no chance to getting marry")
elif age < 18:
    raise TooYoungException("please wait some more time, definitly you will get best match")
else:
    print("Thanks for registration. you will get match details as soon by email..")
