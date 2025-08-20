import json
from datetime import datetime

# --- Helper function for amount validation ---
def is_valid_amount(amount):
    """
    Check if the given amount is a positive float or int.
    """
    try:
        value = float(amount)
        return value > 0
    except (ValueError, TypeError):
        return False

# --- Account class (base for extension) ---
class Account:
    def __init__(self, acc_id, name):
        self.id = acc_id                # Account ID
        self.name = name                # Account holder's name
        self.balance = 0.0              # Account balance as float
        self.history = []               # Transaction history list

    def deposit(self, amount):
        """
        Deposit a valid amount, update balance and log the transaction with timestamp.
        """
        if is_valid_amount(amount):
            amount = float(amount)
            self.balance += amount
            self.log_transaction("Deposited", amount)
            print(f"Deposit successful! New balance: {self.balance:.2f}")
        else:
            print("Deposit failed. Please enter a positive number.")

    def withdraw(self, amount):
        """
        Withdraw a valid amount if sufficient balance, update balance and log transaction.
        """
        if not is_valid_amount(amount):
            print("Withdrawal failed. Amount must be a positive number.")
            return
        amount = float(amount)
        if amount > self.balance:
            print("Withdrawal failed. Insufficient funds.")
        else:
            self.balance -= amount
            self.log_transaction("Withdrew", amount)
            print(f"Withdrawal successful! New balance: {self.balance:.2f}")

    def log_transaction(self, action, amount):
        """
        Create a timestamped string and add it to history.
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"{timestamp} | {action}: {amount:.2f} | Balance: {self.balance:.2f}"
        self.history.append(entry)

    def get_balance(self):
        """
        Print and return the current balance.
        """
        print(f"Current balance: {self.balance:.2f}")
        return self.balance

    def view_history(self):
        """
        Print all transaction entries in history.
        """
        print("----- Transaction History -----")
        if self.history:
            for txn in self.history:
                print(txn)
        else:
            print("No transactions yet.")

    def account_details(self):
        """
        Print account's id, name, and current balance.
        """
        print(f"Account ID: {self.id}")
        print(f"Account Holder: {self.name}")
        print(f"Current Balance: {self.balance:.2f}")

    def to_dict(self):
        """
        Convert account data to dict for JSON storage.
        """
        return {
            "id": self.id,
            "name": self.name,
            "balance": self.balance,
            "history": self.history
        }

    @staticmethod
    def from_dict(data):
        """
        Restore an Account object from dict (used when loading from file).
        """
        acc = Account(data["id"], data["name"])
        acc.balance = data["balance"]
        acc.history = data["history"]
        return acc


# --- Bank class (handles multiple accounts) ---
class Bank:
    def __init__(self):
        self.accounts = {}  # Maps acc_id to Account object

    def create_account(self, acc_id, name):
        if acc_id in self.accounts:
            print("Account ID already exists. Choose a different ID.")
        else:
            self.accounts[acc_id] = Account(acc_id, name)
            print(f"Account created for {name} (ID: {acc_id})")

    def get_account(self, acc_id):
        return self.accounts.get(acc_id)

    def save_to_file(self, filename):
        """
        Save all account data to a JSON file for persistence.
        """
        out = {acc_id: acc.to_dict() for acc_id, acc in self.accounts.items()}
        with open(filename, "w") as f:
            json.dump(out, f, indent=4)
        print(f"All bank data saved to '{filename}'.")

    def load_from_file(self, filename):
        """
        Load account data from file, reconstruct Account objects.
        """
        try:
            with open(filename, "r") as f:
                data = json.load(f)
            for acc_id, acc_data in data.items():
                self.accounts[acc_id] = Account.from_dict(acc_data)
            print(f"Loaded bank data from '{filename}'.")
        except FileNotFoundError:
            print(f"No previous data found in '{filename}'. Starting fresh.")

# --- User Interface (Menus) ---
def main():
    bank = Bank()
    bank.load_from_file("bank.json")

    while True:
        print("\n===== BankLite Main Menu =====")
        print("1. Create New Account")
        print("2. Access Existing Account")
        print("3. Save & Exit")
        choice = input("Choose option (1-3): ")

        if choice == "1":
            acc_id = input("Enter new Account ID: ")
            name = input("Enter Account Holder's Name: ")
            bank.create_account(acc_id, name)

        elif choice == "2":
            acc_id = input("Enter Account ID: ")
            account = bank.get_account(acc_id)
            if account:
                account_menu(account)
            else:
                print("Account not found. Please check ID or create new.")

        elif choice == "3":
            bank.save_to_file("bank.json")
            print("Goodbye! Your data is safe.")
            break
        else:
            print("Invalid selection. Enter 1, 2, or 3.")

def account_menu(account):
    while True:
        print(f"\n- Account: {account.name} (ID: {account.id}) -")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. View Balance")
        print("4. View Transaction History")
        print("5. View Account Details")
        print("6. Back to Main Menu")

        action = input("Choose option (1-6): ")

        if action == "1":
            amt = input("Deposit amount: ")
            account.deposit(amt)
        elif action == "2":
            amt = input("Withdraw amount: ")
            account.withdraw(amt)
        elif action == "3":
            account.get_balance()
        elif action == "4":
            account.view_history()
        elif action == "5":
            account.account_details()
        elif action == "6":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
