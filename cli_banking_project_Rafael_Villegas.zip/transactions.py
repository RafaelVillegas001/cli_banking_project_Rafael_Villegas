import json
import os
from accounts import Account, CheckingAccount, SavingsAccount

DATA_FILE = "data/accounts.json"


def save_accounts(accounts: dict):
    """Save all accounts to JSON file."""
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump({aid: acc.to_dict() for aid, acc in accounts.items()}, f, indent=2)


def load_accounts() -> dict:
    """Load accounts from JSON file. Returns empty dict if file doesn't exist."""
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        raw = json.load(f)

    accounts = {}
    for aid, data in raw.items():
        acc_type = data.get("type", "Account")
        if acc_type == "CheckingAccount":
            acc = CheckingAccount(data["account_id"], data["holder_name"], data["balance"])
        elif acc_type == "SavingsAccount":
            acc = SavingsAccount(data["account_id"], data["holder_name"], data["balance"])
        else:
            acc = Account(data["account_id"], data["holder_name"], data["balance"])
        acc.transactions = data.get("transactions", [])
        accounts[aid] = acc
    return accounts


def get_transaction_history(account: Account) -> list:
    """Return sorted transaction list for an account."""
    return sorted(account.transactions, key=lambda t: t["amount"], reverse=True)