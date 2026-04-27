import json
import os
from models import CheckingAccount, SavingsAccount

DATA_FILE = "accounts.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        # Creates a default profile if the file doesn't exist yet
        return {
            "admin": {
                "password": "password123", 
                "account": {
                    "account_id": "A1", 
                    "holder_name": "Captain Rafael", 
                    "balance": 1000.0, 
                    "transactions": [], 
                    "type": "SavingsAccount"
                }
            }
        }
    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

def login(data):
    print("\n--- Authentication ---")
    username = input("Username: ")
    password = input("Password: ")
    
    if username in data and data[username]["password"] == password:
        print(f"\nWelcome to the terminal, {data[username]['account']['holder_name']}!")
        acc_data = data[username]["account"]
        
        # Rebuild the OOP object from the JSON dictionary
        if acc_data["type"] == "SavingsAccount":
            acc = SavingsAccount(acc_data["account_id"], acc_data["holder_name"], acc_data["balance"])
        else:
            acc = CheckingAccount(acc_data["account_id"], acc_data["holder_name"], acc_data["balance"])
            
        acc.transactions = acc_data["transactions"]
        return username, acc
        
    print("Invalid credentials.")
    return None, None