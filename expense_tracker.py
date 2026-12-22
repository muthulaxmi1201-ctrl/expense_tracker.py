
import csv
import json
import os
from datetime import datetime

expenses = []
file_type = ""

def load_expenses():
    global expenses

    filename = "expenses." + file_type

    if os.path.exists(filename):
        try:
            with open(filename, "r") as file:
                if file_type == "csv":
                    expenses = list(csv.DictReader(file))
                else:
                    expenses = json.load(file)
        except (json.JSONDecodeError, OSError):
            expenses = []

def save_expenses():
    filename = "expenses." + file_type

    if file_type == "csv":
        fields = ["date", "category", "description", "amount"]

        with open(filename, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(expenses)

    else:
        with open(filename, "w") as file:
            json.dump(expenses, file, indent=4)

def add_expense():
    print("\n--- Add Expense ---")

    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Enter a positive amount!")
            return

    except ValueError:
        print("Invalid amount!")
        return

    expense = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses()

    print("Expense added successfully!")

def view_expenses():
    print("\n--- Expense History ---")

    if not expenses:
        print("No expenses found!")
        return

    for i, expense in enumerate(expenses, 1):
        print(f"\nExpense {i}")
        print("Date:", expense["date"])
        print("Category:", expense["category"])
        print("Description:", expense["description"])
        print("Amount: Rs.", expense["amount"])

def total_expenses():
    total = sum(float(e["amount"]) for e in expenses)

    print("\nTotal Expenses: Rs.", total)

def category_summary():
    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])

        summary[category] = summary.get(category, 0) + amount

    print("\n--- Category Summary ---")

    if not summary:
        print("No expenses available!")
        return

    for category, amount in summary.items():
        print(f"{category}: Rs. {amount:.2f}")

def main():
    global file_type

    print("==============================")
    print("       EXPENSE TRACKER")
    print("==============================")

    file_type = input("Choose storage (CSV/JSON): ").lower()

    if file_type not in ["csv", "json"]:
        print("Invalid file format!")
        return

    load_expenses()

    while True:
        print("\n1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
