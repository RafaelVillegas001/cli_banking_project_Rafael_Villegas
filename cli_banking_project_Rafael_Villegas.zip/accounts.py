class Account:
    def __init__(self, account_id, holder_name, balance=0.0):
        self.account_id = account_id
        self.holder_name = holder_name
        self.balance = float(balance)
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append({"type": "Deposit", "amount": amount})
            return True
        raise ValueError("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.transactions.append({"type": "Withdrawal", "amount": amount})
            return True
        raise ValueError("Insufficient funds or invalid amount.")

    def to_dict(self):
        # Prepares the object to be saved as JSON
        return {
            "account_id": self.account_id,
            "holder_name": self.holder_name,
            "balance": self.balance,
            "transactions": self.transactions,
            "type": self.__class__.__name__
        }

class CheckingAccount(Account):
    def __init__(self, account_id, holder_name, balance=0.0):
        super().__init__(account_id, holder_name, balance)

class SavingsAccount(Account):
    def __init__(self, account_id, holder_name, balance=0.0, interest_rate=0.05):
        super().__init__(account_id, holder_name, balance)
        self.interest_rate = interest_rate

    # Recursive logic requirement
    def calculate_interest_recursive(self, years, principal):
        if years == 0:
            return principal
        return self.calculate_interest_recursive(years - 1, principal * (1 + self.interest_rate))