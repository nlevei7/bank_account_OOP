class bank_name:

    def __init__(self, owner, balance):
        # attributes
        self.owner = owner
        self.balance = balance

    # methods
    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner} deposited ${amount}. New balance: ${self.balance}")
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{self.owner} withdrew ${amount}, New balance: ${self.balance}")
        else:
            print(f"{self.owner} has insufficient funds to withdraw ${amount}.")
    
    def show_balance(self):
        print(f"{self.owner}'s current balance: ${self.balance}")

# create two accounts
account1 = bank_name("Chanel", 1000000)
account2 = bank_name("Lauren", 700000)

# Do some deposits and withdrawals
account1.deposit(670000)
account1.withdraw(200000)
account1.show_balance()

account2.deposit(500000)
account2.withdraw(300000)
account2.show_balance()
