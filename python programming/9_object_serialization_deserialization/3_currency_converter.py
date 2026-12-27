import requests
url = "https://api.frankfurter.dev/v1/latest?base=USD&symbols=INR"
response = requests.get(url)
bitcoin_information =  response.json()
print(type(bitcoin_information))
print(bitcoin_information)

print()

amount = int(input("Enter Amount Doller : "))
one_doller_price_in_rs = bitcoin_information['rates']['INR']
convert_into_rs = amount * one_doller_price_in_rs

print("Total Amount in RS : ", convert_into_rs," RS")