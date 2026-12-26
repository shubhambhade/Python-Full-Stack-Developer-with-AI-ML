def bank_account(intial_balance):
    balance = intial_balance

    def deposit(deposit_amount):
        nonlocal balance
        balance += deposit_amount
        print("amount deposited in your account : ",deposit_amount)
        print("Current Balance : ", balance)

    def withdraw(withdraw_amount):
        nonlocal balance
        if balance < withdraw_amount:
            print("insufficient balance")
        else:
            balance -= withdraw_amount
            print("amount withdraw from your account : ", withdraw_amount)
            print("Current Balance : ", balance)
            
    def check_balance():
        print("Total Amount in your account : ", balance)
    return deposit, withdraw, check_balance

# create account
deposit , withdraw, check_balance = bank_account(50000)

deposit(10000)
withdraw(20000)
check_balance()


