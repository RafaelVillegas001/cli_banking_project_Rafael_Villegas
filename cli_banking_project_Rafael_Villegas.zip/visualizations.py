import matplotlib.pyplot as plt
import pandas as pd


def plot_balance_overview(accounts: dict):
    """Bar chart of all account balances."""
    if not accounts:
        print("No accounts to display.")
        return

    names = [f"{acc.holder_name}\n({acc.account_id})" for acc in accounts.values()]
    balances = [acc.balance for acc in accounts.values()]

    plt.figure(figsize=(8, 5))
    bars = plt.bar(names, balances, color=["steelblue" if b >= 0 else "salmon" for b in balances])
    plt.title("Account Balance Overview")
    plt.ylabel("Balance ($)")
    plt.xlabel("Account")
    for bar, val in zip(bars, balances):
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                 f"${val:,.2f}", ha="center", va="bottom", fontsize=9)
    plt.tight_layout()
    plt.show()


def plot_transaction_history(account):
    """Pie chart of deposits vs withdrawals for one account."""
    transactions = account.transactions
    if not transactions:
        print("No transactions found for this account.")
        return

    df = pd.DataFrame(transactions)
    summary = df.groupby("type")["amount"].sum()

    plt.figure(figsize=(6, 6))
    plt.pie(summary, labels=summary.index, autopct="%1.1f%%",
            colors=["mediumseagreen", "tomato"], startangle=140)
    plt.title(f"Transaction Breakdown — {account.holder_name} ({account.account_id})")
    plt.tight_layout()
    plt.show()


def plot_interest_projection(savings_account, years=10):
    """Line chart showing compound interest growth over N years."""
    balances = []
    for y in range(years + 1):
        projected = savings_account.calculate_interest_recursive(y, savings_account.balance)
        balances.append(projected)

    plt.figure(figsize=(8, 5))
    plt.plot(range(years + 1), balances, marker="o", color="darkorange")
    plt.title(f"Interest Projection — {savings_account.holder_name} ({years} Years)")
    plt.xlabel("Years")
    plt.ylabel("Projected Balance ($)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.show()