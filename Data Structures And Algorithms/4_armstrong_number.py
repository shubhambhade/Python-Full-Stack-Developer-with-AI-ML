# check number is armstrong or not

def armstrong_number(num):
    power = len(str(num))
    addition = 0
    for i in str(num):
        addition += int(i) ** power
    if num == addition:
        return True
    else:
        return False

number = int(input("Enter Number : "))

if armstrong_number(number):
    print("Number is armstrong")
else:
    print("number is not armstrong")
