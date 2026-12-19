# Name: B Yakshita
# ERP Number: RU-25-10371
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, holder, balance=0):
        self._account_number = account_number  # protected attribute
        self.holder = holder
        self.__balance = float(balance)        # private attribute
        self.transaction_history = []
        BankAccount.total_accounts += 1
        self.transaction_history.append("Account opened with balance " + str(balance))

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and len(number) >= 6

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append("Deposited " + str(amount))
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.transaction_history.append("Withdrawn " + str(amount))
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer failed: invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.transaction_history.append("Transferred " + str(amount) + " to " + other._account_number)
        other.transaction_history.append("Received " + str(amount) + " from " + self._account_number)
        print("Transfer successful.")

    def get_balance(self):
        return self.__balance

    def display(self):
        print("Account:", self._account_number, "| Holder:", self.holder,
              "| Balance: Rs.", round(self.__balance, 2))

    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
            print("Interest rate updated.")
        else:
            print("Interest rate cannot be negative.")

accounts = {}

while True:
    print("\n--- BANK MENU ---")
    print("1.Create account 2.Deposit 3.Withdraw 4.Transfer")
    print("5.Check balance 6.Update interest rate 7.Show accounts 0.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        number = input("Enter account number (at least 6 digits): ")
        if not BankAccount.validate_account_number(number) or number in accounts:
            print("Invalid or already used account number.")
        else:
            holder = input("Enter account holder name: ")
            balance = float(input("Enter opening balance: "))
            accounts[number] = BankAccount(number, holder, balance)
            print("Account created.")
    elif choice in ["2", "3", "5"]:
        number = input("Enter account number: ")
        if number not in accounts:
            print("Account not found.")
        elif choice == "2":
            accounts[number].deposit(float(input("Amount: ")))
        elif choice == "3":
            accounts[number].withdraw(float(input("Amount: ")))
        else:
            accounts[number].display()
    elif choice == "4":
        source = input("From account: ")
        target = input("To account: ")
        if source in accounts and target in accounts:
            accounts[source].transfer(accounts[target], float(input("Amount: ")))
        else:
            print("Both accounts must exist.")
    elif choice == "6":
        BankAccount.update_interest_rate(float(input("New annual interest rate (%): ")))
    elif choice == "7":
        for account in accounts.values():
            account.display()
        print("Total accounts:", BankAccount.total_accounts)
        print("Current bank interest rate:", BankAccount.interest_rate, "%")
    elif choice == "0":
        break
    else:
        print("Invalid choice.")
