class barrick:
    def __init__(self, name, balance, account_number):
        self.name = name
        self.balance = balance
        self.account_number = account_number
    def deposit(self, amount):
        if amount > 500:
            self.balance+=amount
        else:
            print("Deposit amount must be greater than 500")
    def withdraw(self, amount):
        if amount <= self.balance:
            if amount < 10000:
                print("Withdrawal amount must be greater than 10000")
            else:
                self.balance -= amount
        else:
            print("Insufficient funds")
    def display(self):
        print(f"Account Holder: {self.name}")
        print(f"Account Number: {self.account_number}")
        print(f"Balance: {self.balance}") 
        print("Thank you for banking with us!")
while True:
    print("Welcome to Barrick Bank")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Display Account Details")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        name = input("Enter your name: ")
        balance = float(input("Enter initial balance: "))
        account_number = int(input("Enter account number: "))
        account = barrick(name, balance, account_number)
        print("Account created successfully!")
    elif choice == 2:
        amount = float(input("Enter amount to deposit: "))
        account.deposit(amount)
    elif choice == 3:
        amount = float(input("Enter amount to withdraw: "))
        account.withdraw(amount)
    elif choice == 4:
        account.display()
    elif choice == 5:
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid choice! Please try again.")