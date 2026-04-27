import uuid
from accounts import CheckingAccount, SavingsAccount
from transactions import save_accounts, load_accounts, get_transaction_history
from auth import register, login
from visualizations import plot_balance_overview, plot_transaction_history, plot_interest_projection

accounts = {}


# ── Helpers ──────────────────────────────────────────────────────────────────

def generate_id():
    return str(uuid.uuid4())[:8].upper()


def get_account(prompt="Enter Account ID: ") -> object | None:
    aid = input(prompt).strip().upper()
    acc = accounts.get(aid)
    if not acc:
        print("Account not found.")
    return acc


def input_float(prompt: str) -> float:
    while True:
        try:
            val = float(input(prompt))
            return val
        except ValueError:
            print("Please enter a valid number.")


# ── Auth ──────────────────────────────────────────────────────────────────────

def auth_menu():
    while True:
        print("\n=== Welcome to PyBank ===")
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            u = input("Username: ").strip()
            p = input("Password: ").strip()
            if login(u, p):
                print(f"\nWelcome back, {u}!")
                return True
            print("Invalid credentials.")
        elif choice == "2":
            u = input("New username: ").strip()
            p = input("New password: ").strip()
            if register(u, p):
                print("Account created! Please log in.")
            else:
                print("Username already taken.")
        elif choice == "3":
            return False


# ── Account Operations ────────────────────────────────────────────────────────

def create_account():
    print("\n-- Create Account --")
    name = input("Account holder name: ").strip()
    print("Type: 1) Checking  2) Savings")
    t = input("Choice: ").strip()
    acc_id = generate_id()
    initial = input_float("Initial deposit ($): ")
    if t == "2":
        rate = input_float("Interest rate (e.g. 0.05 for 5%): ")
        acc = SavingsAccount(acc_id, name, initial, interest_rate=rate)
    else:
        acc = CheckingAccount(acc_id, name, initial)
    accounts[acc_id] = acc
    save_accounts(accounts)
    print(f"Account created! Your ID: {acc_id}")


def deposit():
    acc = get_account()
    if not acc:
        return
    amount = input_float("Deposit amount: $")
    try:
        acc.deposit(amount)
        save_accounts(accounts)
        print(f"Deposited ${amount:,.2f}. New balance: ${acc.balance:,.2f}")
    except ValueError as e:
        print(e)


def withdraw():
    acc = get_account()
    if not acc:
        return
    amount = input_float("Withdrawal amount: $")
    try:
        acc.withdraw(amount)
        save_accounts(accounts)
        print(f"Withdrew ${amount:,.2f}. New balance: ${acc.balance:,.2f}")
    except ValueError as e:
        print(e)


def view_balance():
    acc = get_account()
    if acc:
        print(f"\n{acc.holder_name} ({acc.__class__.__name__}) — Balance: ${acc.balance:,.2f}")


def view_transactions():
    acc = get_account()
    if not acc:
        return
    history = get_transaction_history(acc)
    if not history:
        print("No transactions yet.")
        return
    print(f"\n-- Transactions for {acc.holder_name} --")
    for t in history:
        print(f"  {t['type']:<12} ${t['amount']:>10,.2f}")


def search_accounts():
    query = input("Search by name: ").strip().lower()
    results = [a for a in accounts.values() if query in a.holder_name.lower()]
    if not results:
        print("No accounts found.")
    for acc in results:
        print(f"  {acc.account_id} | {acc.holder_name} | ${acc.balance:,.2f} | {acc.__class__.__name__}")


def interest_projection():
    acc = get_account()
    if not acc:
        return
    if not isinstance(acc, SavingsAccount):
        print("Interest projection is only available for Savings Accounts.")
        return
    years = int(input_float("Project over how many years? "))
    projected = acc.calculate_interest_recursive(years, acc.balance)
    print(f"Projected balance after {years} years: ${projected:,.2f}")
    plot_interest_projection(acc, years)


# ── Main Menu ─────────────────────────────────────────────────────────────────

def main_menu():
    while True:
        print("\n=== PyBank Main Menu ===")
        print("1.  Create Account")
        print("2.  Deposit")
        print("3.  Withdraw")
        print("4.  View Balance")
        print("5.  View Transactions")
        print("6.  Search Accounts")
        print("7.  Interest Projection (Savings)")
        print("8.  Chart: All Balances")
        print("9.  Chart: Transaction Breakdown")
        print("10. Logout")
        choice = input("Choice: ").strip()
        actions = {
            "1": create_account,
            "2": deposit,
            "3": withdraw,
            "4": view_balance,
            "5": view_transactions,
            "6": search_accounts,
            "7": interest_projection,
            "8": lambda: plot_balance_overview(accounts),
            "9": lambda: plot_transaction_history(get_account()),
        }
        if choice == "10":
            print("Logged out.")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid choice.")


# ── Entry Point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    accounts = load_accounts()
    if auth_menu():
        main_menu()