class bank:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        self.balance -= amount
bank1=bank("karan",100000)
print(bank1.balance)
bank1.deposit(50000)
print(bank1.balance)