class BankAccount:
    def __init__(self,user_name,balance = 0.0):
        self.user_name = user_name
        self.__balance =  balance

    def get_balance(self):
        return self.__balance

    def withdraw(self,amount):
        if amount <= 0 :
            print("Invalid deposit amount")
        elif amount > self.__balance:
            print("Insufficient Amount")
        else:
            self.__balance -= amount
            print("Balance withdraw successful")
    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount deposit")
        else:
            self.__balance += amount
            print("Amount deposited successful")

account = BankAccount("Shubham")
deposit_amount = int(input("Enter Deposit Amount : "))
account.deposit(deposit_amount)
withdraw_amount = int(input("Enter Withdraw Amount : "))
account.withdraw(withdraw_amount)
print("Current balance:", account.get_balance())
