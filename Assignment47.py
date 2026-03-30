class BankAccount:
    def __init__(self, accountNumber, name, balance):
        self.accountNumber = accountNumber
        self.name = name
        self.balance = balance

    def Deposit(self, amount):
        self.balance += amount

    def Withdrawal(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance!")

    def bankFees(self):
        self.balance -= self.balance * 0.05

    def display(self):
        print("Account Number :", self.accountNumber)
        print("Account Name :", self.name)
        print("Account Balance :", self.balance, "₹")

# Example usage
newAccount = BankAccount(2178514584, "Mandy", 2800)
newAccount.Withdrawal(700)
newAccount.Deposit(1000)
newAccount.display()