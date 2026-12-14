import json
accounts={}
def load_accounts():
    global accounts
    try:
        with open('accounts.json', 'r') as f:
            accounts = json.load(f)
    except FileNotFoundError:
        accounts = {}
def save_accounts():
    with open('accounts.json', 'w') as f:
        json.dump(accounts, f, indent=4)
def create_account(account_number, account_holder,pin, initial_balance):
    if account_number in accounts:
        return ("Account already exists.")
    accounts[account_number] = {
        'account_holder': account_holder,
        'account_pin': pin,
        'balance': initial_balance
    }
    save_accounts()
    return ("Account created successfully.")
def account_details(account_number):
    if account_number not in accounts:
        return ("Account not found.")
    print(f"Account Number: {account_number}")
    print(f"Account Holder: {accounts[account_number]['account_holder']}")
    print(f"Balance: {accounts[account_number]['balance']}")
    print("-----------------------------") 
def deposit(account_number,amount):
    if account_number not in accounts:
        return ("Account not found.")
    if amount<=0:
        return ("Deposit amount must be greater than zero.")
    accounts[account_number]['balance'] += amount
    save_accounts()
    return (f"Deposit successful. New balance: {accounts[account_number]['balance']}")
def withdraw(account_number,amount):
    if account_number not in accounts:
        return ("Account not found.")
    if amount<=0:
        return ("Withdrawal amount must be greater than zero.")
    if accounts[account_number]['balance'] < amount:
        return ("Insufficient funds.")
    accounts[account_number]['balance'] -= amount
    save_accounts()
    return (f"Withdrawal successful. New balance: {accounts[account_number]['balance']}")
def delete_account(account_number):
    if account_number not in accounts:
        return ("Account not found.")
    del accounts[account_number]
    save_accounts()
    return (f"Account {account_number} deleted successfully.")
def transfer_funds(from_account, to_account, amount):
    if from_account not in accounts:
        return ("Source account not found.")
    if to_account not in accounts:
        return ("Destination account not found.")
    if amount <= 0:
        return ("Transfer amount must be greater than zero.")
    if accounts[from_account]['balance'] < amount:
        return ("Insufficient funds in source account.")
    accounts[from_account]['balance'] -= amount
    accounts[to_account]['balance'] += amount
    save_accounts()
    return (f"Transfer successful. New balance of {from_account}: {accounts[from_account]['balance']}, New balance of {to_account}: {accounts[to_account]['balance']}")
def main():
    load_accounts()
    while True:
        print("Welcome to the Banking System")
        print("1. Create Account")
        print("2. View Account Details")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Delete Account")
        print("6. Transfer Funds")
        print("7. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            account_number = int(input("Enter account number: "))
            account_holder = input("Enter account holder name: ")
            pin = input("Enter account PIN number: ")
            initial_balance = float(input("Enter initial balance: "))
            create_account(account_number, account_holder, pin, initial_balance)
        elif choice == '2':
            account_number = input("Enter account number: ")
            pin = input("Enter account PIN number: ")
            if account_number in accounts and accounts[account_number]['account_pin'] == pin:
                account_details(account_number)
            else:
                print("Invalid account number or invalid PIN.")
        elif choice == '3':
            account_number = input("Enter account number: ")
            pin = input("Enter account PIN number: ")
            if account_number in accounts and accounts[account_number]['account_pin'] == pin:
                amount = float(input("Enter amount to deposit: "))
                deposit(account_number, amount)
            else:
                print("Invalid account number or invalid PIN.")
        elif choice == '4':
            account_number = input("Enter account number: ")
            pin = input("Enter account PIN number: ")
            if account_number in accounts and accounts[account_number]['account_pin'] == pin:
                amount = float(input("Enter amount to withdraw: "))
                withdraw(account_number, amount)
            else:
                print("Invalid account number or invalid PIN.")
        elif choice == '5':
            account_number = input("Enter account number: ")
            pin = input("Enter account PIN number: ")
            if account_number in accounts and accounts[account_number]['account_pin'] == pin:
                delete_account(account_number)
            else:
                print("Invalid account number or invalid PIN.")
        elif choice == '6':
            from_account = input("Enter source account number: ")
            to_account = input("Enter destination account number: ")
            amount = float(input("Enter amount to transfer: "))
            pin = input("Enter source account PIN number: ")
            if from_account in accounts and accounts[from_account]['account_pin'] == pin:
                transfer_funds(from_account, to_account, amount)
                print(f"Transfer successful. New balance of {from_account}: {accounts[from_account]['balance']}, New balance of {to_account}: {accounts[to_account]['balance']}")
            else:
                print("Invalid source account number or invalid PIN.")
        elif choice == '7':
            print("Exiting the Banking System. Goodbye!")
            exit()
if __name__ == "__main__":
    main()
    