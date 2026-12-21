class BankAccount:

    def __init__(self, account_id, name, pin):
        pin = str(pin)
        if len(pin) != 4 or not pin.isdigit():
            raise ValueError("PIN must be exactly 4 digits.")
        self.account_id = str(account_id)
        self.name = name
        self.pin = pin
        self.balance = 0.0  # a new account starts with zero balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.balance:
            print("Insufficient funds.")
            return False
        self.balance -= amount
        return True

    def get_balance(self):
        return self.balance

    def check_pin(self, pin):
        return self.pin == str(pin)

    def __str__(self):
        return f"Account {self.account_id} ({self.name}): balance {self.balance:.2f}"


class ATM:
    #Keeps a dictionary of BankAccount objects, keyed by account id.

    def __init__(self):
        self.accounts = {}

    def add_account(self, account):
        if account.account_id in self.accounts:
            raise ValueError("Account id must be unique.")
        self.accounts[account.account_id] = account #This constraint makes sure that the account being added isn't already in the bank system.

    def login(self):
        """Ask for ID and PIN. Returns the matching account, or None."""
        account_id = input("ID: ").strip() #strip() assures that spaces and newlines do not affect the inputted result.
        pin = input("PIN: ").strip()
        account = self.accounts.get(account_id)
        if account is not None and account.check_pin(pin):
            print(f"\nWelcome, {account.name}!")
            return account
        print("Invalid ID or PIN.")
        return None

    @staticmethod
    def read_amount(prompt):
        #Read a number from the user; returns None if the input is not a number.
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")
            return None

    def menu(self, account):
        while True:
            print("1. Deposit")
            print("2. Withdraw")
            print("3. View Balance")
            print("0. Exit")
            choice = input("Select > ").strip()

            if choice == "1":
                amount = self.read_amount("Amount to deposit: ")
                if amount is not None and account.deposit(amount):
                    print(f"Deposited {amount:.2f}.")
            elif choice == "2":
                amount = self.read_amount("Amount to withdraw: ")
                if amount is not None and account.withdraw(amount): #both deposit and withdraw methods are taken from part 1 in bank account class.
                    print(f"Withdrew {amount:.2f}.")
            elif choice == "3":
                print(f"Current balance: {account.get_balance():.2f}")
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid option, choose 0-3.")

    def run(self):
        account = None
        while account is None:
            account = self.login()
        self.menu(account)
