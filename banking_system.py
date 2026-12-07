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
def create_account(account_number, account_holder, initial_balance):
    if account_number in accounts:
        return ("Account already exists.")
    accounts[account_number] = {
        'account_holder': account_holder,
        'balance': initial_balance
    }
    save_accounts()
    return ("Account created successfully.")
def account_details(account_number):
    if account_number not in accounts.items():
        return ("Account not found.")
    print(f"Account Number: {account_number}")
    print(f"Account Holder: {accounts[account_number]['account_holder']}")
    print(f"Balance: {accounts[account_number]['balance']}")
    print("-----------------------------") 