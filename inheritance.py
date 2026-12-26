
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. Balance: {self.balance}")


class SavingsAccount(Account):  # inherits Account
    def __init__(self, owner, balance=0, rate=0.05):
        super().__init__(owner, balance)
        self.rate = rate

    def add_profit(self):
        self.deposit(self.balance * self.rate)


acc = SavingsAccount("Fatima", 10000)

acc.deposit(5000)
acc.add_profit()
