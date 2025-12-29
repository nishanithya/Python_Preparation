class BankAccount:
    bank_name = "ABC Bank"

    def __init__(self, account_holder, balance=0):
        self.holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Deposit amount must be greater than 0.")
            self.balance += amount
            print(f"Deposited {amount}. New balance is {self.balance}.")
        except ValueError as e:
            print("Error:", e)

    def withdraw(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Withdrawal amount must be greater than 0.")
            if amount > self.balance:
                raise ValueError("Insufficient funds for this withdrawal.")
            self.balance -= amount
            print(f"Withdrew {amount}. New balance is {self.balance}.")
        except ValueError as e:
            print("Error:", e)

    def display_account_info(self):
        print(f"\nAccount Holder: {self.holder}")
        print(f"Bank Name: {BankAccount.bank_name}")
        print(f"Balance: {self.balance}")



b1 = BankAccount("Nithiya", 1000)
b1.display_account_info()
b1.deposit(500)
b1.withdraw(200)
b1.deposit(-100)        
b1.withdraw(2000)       
b1.withdraw(-50)       
b1.display_account_info()
