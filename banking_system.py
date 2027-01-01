class BankAccount:

    def __init__(self, account_holder, account_number, balance=0):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
        self.transactions = []

    def display_account_details(self):
        print("\n----- ACCOUNT DETAILS -----")
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        self.check_balance()

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited: Rs. {amount}")
            print("Amount deposited successfully!")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn: Rs. {amount}")
            print("Amount withdrawn successfully!")

    def check_balance(self):
        print("Current Balance: Rs.", self.balance)

    def transaction_history(self):
        print("\n----- TRANSACTION HISTORY -----")
        if not self.transactions:
            print("No transactions found.")
        else:
            for transaction in self.transactions:
                print(transaction)


class BankingSystem:

    def __init__(self):
        self.accounts = {}

    def create_account(self):
        name = input("Enter Account Holder Name: ")
        account_number = input("Enter Account Number: ")

        if not name.strip() or not account_number.strip():
            print("Name and account number cannot be empty.")
            return

        if account_number in self.accounts:
            print("Account number already exists!")
            return

        try:
            balance = float(input("Enter Initial Balance: "))

            if balance < 0:
                print("Balance cannot be negative!")
                return

            account = BankAccount(name, account_number, balance)
            self.accounts[account_number] = account

            print("Account created successfully!")

        except ValueError:
            print("Please enter a valid balance!")

    def find_account(self):
        account_number = input("Enter Account Number: ")
        account = self.accounts.get(account_number)

        if account is None:
            print("Account not found!")

        return account

    def run(self):

        while True:
            print("\n===== PYTHON BANKING SYSTEM =====")
            print("1. Create Account")
            print("2. Account Details")
            print("3. Deposit Money")
            print("4. Withdraw Money")
            print("5. Check Balance")
            print("6. Transaction History")
            print("7. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.create_account()

            elif choice == "2":
                account = self.find_account()
                if account:
                    account.display_account_details()

            elif choice == "3":
                account = self.find_account()
                if account:
                    try:
                        amount = float(input("Enter deposit amount: "))
                        account.deposit(amount)
                    except ValueError:
                        print("Please enter a valid amount!")

            elif choice == "4":
                account = self.find_account()
                if account:
                    try:
                        amount = float(input("Enter withdrawal amount: "))
                        account.withdraw(amount)
                    except ValueError:
                        print("Please enter a valid amount!")

            elif choice == "5":
                account = self.find_account()
                if account:
                    account.check_balance()

            elif choice == "6":
                account = self.find_account()
                if account:
                    account.transaction_history()

            elif choice == "7":
                print("Thank you for using Python Banking System!")
                break

            else:
                print("Invalid choice! Please try again.")


if __name__ == "__main__":
    banking_system = BankingSystem()
    banking_system.run()
