import csv
from datetime import datetime

def add_expense(amount, category, description):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open('expenses.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category, description])
    print("✅ Expense added successfully!")

def show_expenses():
    try:
        with open('expenses.csv', 'r') as file:
            print("\n--- Your Expenses ---")
            print("Date | Amount | Category | Description")
            for row in csv.reader(file):
                print(" | ".join(row))
    except FileNotFoundError:
        print("No expenses recorded yet.")

# Main Menu
while True:
    print("\n1. Add Expense\n2. View Expenses\n3. Exit")
    choice = input("Choose an option: ")
    
    if choice == '1':
        amt = input("Amount: ")
        cat = input("Category (Food/Travel/mobile/rent): ")
        desc = input("Description: ")
        add_expense(amt, cat, desc)
    elif choice == '2':
        show_expenses()
    elif choice == '3':
        break