PyBank Application
PyBank is a robust, terminal-based Python banking application. It provides users with a complete suite of financial tools, including secure authentication, object-oriented account management (Checking and Savings), transaction tracking, and interactive data visualization.

All user credentials and banking data are persistently stored locally using JSON formats.


🚀 Features

Authentication & Security - 
User Registration & Login: Secure system requiring users to register and log in before accessing banking tools.
Password Hashing: Utilizes SHA-256 encryption to securely hash and store user passwords.

Account Management -
Account Types: Support for both standard Checking Accounts and Savings Accounts (with customizable interest rates).
Unique ID Generation: Automatically assigns a unique 8-character alphanumeric ID to every new account.
Search Functionality: Easily look up specific accounts by the account holder's name.

Financial Operations - 
Deposits & Withdrawals: Securely add or remove funds with built-in validation to prevent negative deposits or overdrafts.
Transaction History: Maintains a chronological log of all deposits and withdrawals for each account.
Recursive Interest Projections: Savings accounts feature a recursive calculation tool to project future balances based on compound interest over a specified number of years.

Data Visualization -
PyBank integrates pandas and matplotlib to provide graphical insights into your financial data:
Balance Overview: A bar chart comparing the total balances across all registered accounts.
Transaction Breakdown: A pie chart illustrating the ratio of deposits to withdrawals for a specific account.
Interest Projection Chart: A line graph plotting the projected growth of a savings account over time.


📋 Prerequisites
Before running the application, ensure you have Python 3.x installed on your system.
You will also need to install the required external libraries for data handling and visualization. You can install these via pip:

Bash
pip install pandas matplotlib


🛠️ How to Run the Application
Step 1: Download the Code - 
Ensure all the provided Python files are downloaded and located in the same directory:

main.py (The main entry point)

accounts.py

auth.py

transactions.py

visualizations.py

data_manager.py

Step 2: Start the Application -
Open your terminal or command prompt, navigate to the directory containing the project files, and execute the main script:

python main.py

Step 3: Using the App - 
Upon launching, you will be greeted by the Auth Menu. Choose option 2 to register a new user profile.
Once registered, choose option 1 to log in with your new credentials.
You will then enter the PyBank Main Menu, where you can create accounts, process transactions, and generate visual charts.



