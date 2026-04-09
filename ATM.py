class ATM:
    def __init__(self, balance=1000):
        self.balance = balance

    def check_balance(self):
        print("Balance:", self.balance)

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)


atm = ATM()

while True:
    print("\n1.Check Balance  2.Deposit  3.Withdraw  4.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        atm.check_balance()

    elif choice == "2":
        amt = float(input("Enter amount: "))
        atm.deposit(amt)

    elif choice == "3":
        amt = float(input("Enter amount: "))
        atm.withdraw(amt)

    elif choice == "4":
        break

    else:
        print("Invalid choice")