import datetime
import csv
import os

# -------------------------------
# Intelligent Banking Transaction Simulator
# -------------------------------

accounts = {}

def generate_account_number():
    return f"AC{datetime.datetime.now().strftime('%H%M%S')}"

def create_account():
    name = input("Enter Account Holder Name: ")
    try:
        initial_deposit = float(input("Enter Initial Deposit: "))
        if initial_deposit < 0:
            print("❌ Initial deposit cannot be negative!")
            return
    except ValueError:
        print("❌ Invalid input. Please enter a valid number.")
        return

    acc_no = generate_account_number()
    accounts[acc_no] = {
        "name": name,
        "balance": initial_deposit,
        "transactions": [
            {
                "date": datetime.date.today(),
                "type": "Deposit",
                "amount": initial_deposit,
                "balance": initial_deposit
            }
        ]
    }
    print("\n✅ Account created successfully!")
    print(f"Account Number: {acc_no}")
    print("-----------------------------------------------------")

def deposit_money():
    acc_no = input("Enter Account Number: ")
    if acc_no not in accounts:
        print("❌ Account not found.")
        return
    try:
        amount = float(input("Enter Deposit Amount: "))
        if amount <= 0:
            print("❌ Amount must be greater than zero.")
            return
    except ValueError:
        print("❌ Invalid input.")
        return
    
    accounts[acc_no]["balance"] += amount
    accounts[acc_no]["transactions"].append({
        "date": datetime.date.today(),
        "type": "Deposit",
        "amount": amount,
        "balance": accounts[acc_no]["balance"]
    })
    print(f"✅ Deposited ₹{amount:.2f} successfully!")

def withdraw_money():
    acc_no = input("Enter Account Number: ")
    if acc_no not in accounts:
        print("❌ Account not found.")
        return
    try:
        amount = float(input("Enter Withdrawal Amount: "))
        if amount <= 0:
            print("❌ Amount must be greater than zero.")
            return
    except ValueError:
        print("❌ Invalid input.")
        return

    if accounts[acc_no]["balance"] < amount:
        print("❌ Insufficient balance.")
        return
    
    accounts[acc_no]["balance"] -= amount
    accounts[acc_no]["transactions"].append({
        "date": datetime.date.today(),
        "type": "Withdraw",
        "amount": amount,
        "balance": accounts[acc_no]["balance"]
    })
    print(f"✅ Withdrawn ₹{amount:.2f} successfully!")

def check_balance():
    acc_no = input("Enter Account Number: ")
    if acc_no not in accounts:
        print("❌ Account not found.")
        return
    print(f"💰 Current Balance for {acc_no}: ₹{accounts[acc_no]['balance']:.2f}")

def view_transaction_history():
    acc_no = input("Enter Account Number: ")
    if acc_no not in accounts:
        print("❌ Account not found.")
        return

    print(f"\nTransaction History for Account: {acc_no}")
    print("-----------------------------------------------------")
    print("Date         | Type      | Amount   | Balance")
    print("-----------------------------------------------------")
    for t in accounts[acc_no]["transactions"]:
        print(f"{t['date']} | {t['type']:<9} | {t['amount']:<8} | {t['balance']}")
    print("-----------------------------------------------------")
    print(f"Current Balance: ₹{accounts[acc_no]['balance']}\n")

def download_bank_statement():
    acc_no = input("Enter Account Number: ")
    if acc_no not in accounts:
        print("❌ Account not found.")
        return

    file_format = input("Choose file format (txt/csv): ").lower()
    filename = f"{acc_no}_statement.{file_format}"

    if file_format == "csv":
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Type", "Amount", "Balance"])
            for t in accounts[acc_no]["transactions"]:
                writer.writerow([t['date'], t['type'], t['amount'], t['balance']])
    elif file_format == "txt":
        with open(filename, "w") as file:
            file.write(f"Transaction History for Account: {acc_no}\n")
            file.write("-----------------------------------------------------\n")
            file.write("Date         | Type      | Amount   | Balance\n")
            file.write("-----------------------------------------------------\n")
            for t in accounts[acc_no]["transactions"]:
                file.write(f"{t['date']} | {t['type']:<9} | {t['amount']:<8} | {t['balance']}\n")
            file.write("-----------------------------------------------------\n")
            file.write(f"Current Balance: ₹{accounts[acc_no]['balance']}\n")
    else:
        print("❌ Invalid format.")
        return

    print(f"✅ Bank statement downloaded successfully as '{filename}'!")

def main():
    while True:
        print("\n===== Intelligent Banking Transaction Simulator =====")
        print("1. Create New Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. View Transaction History")
        print("6. Download Bank Statement")
        print("7. Exit")
        print("=====================================================")

        choice = input("Enter your choice: ")
        if choice == "1":
            create_account()
        elif choice == "2":
            deposit_money()
        elif choice == "3":
            withdraw_money()
        elif choice == "4":
            check_balance()
        elif choice == "5":
            view_transaction_history()
        elif choice == "6":
            download_bank_statement()
        elif choice == "7":
            print("👋 Thank you for using Intelligent Banking Simulator!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
