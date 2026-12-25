import json
import math
import os
from datetime import date

FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r") as f:
            expenses = json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Saved expense data could not be read. Starting with an empty list.")
        return []
    return expenses if isinstance(expenses, list) else []


def valid_date(day):
    try:
        date.fromisoformat(day)
    except ValueError:
        return False
    return True


def valid_amount(amount):
    return math.isfinite(amount) and amount > 0

def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)

def add_expense(expenses):
    day = input("Date (YYYY-MM-DD, blank for today): ").strip() or str(date.today())
    if not valid_date(day):
        print("Please enter the date as YYYY-MM-DD.")
        return
    category = input("Category (Food, Transport, Study, Other): ").strip()
    if not category:
        print("Category cannot be empty.")
        return
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Please enter a valid amount.")
        return
    if not valid_amount(amount):
        print("Amount must be greater than zero.")
        return
    note = input("Note: ").strip()
    expenses.append({"date": day, "category": category, "amount": amount, "note": note})
    save_expenses(expenses)
    print("Expense added.")

def view_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    for e in expenses:
        print(e["date"], "|", e["category"], "|", e["amount"], "|", e["note"])
    print("Total:", sum(e["amount"] for e in expenses))

def total_by_category(expenses):
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    for category, total in totals.items():
        print(category, ":", total)

def monthly_total(expenses):
    month = input("Month (YYYY-MM): ").strip()
    total = sum(e["amount"] for e in expenses if e["date"].startswith(month))
    print("Total for", month, ":", total)

def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add Expense\n2. View All\n3. Total by Category\n4. Monthly Total\n5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_by_category(expenses)
        elif choice == "4":
            monthly_total(expenses)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
