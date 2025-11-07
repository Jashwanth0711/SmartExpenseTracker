import json
import time
from datetime import datetime
import calendar
import os

def log_and_time(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        start_dt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        try:
            result = func(*args, **kwargs)
        finally:
            end_time = time.time()
            duration = end_time - start_time
            log_entry = f"[{start_dt}] Function '{func.__name__}' executed in {duration:.4f}s\n"
            with open("app_log.txt", "a") as log:
                log.write(log_entry)
        return result
    return wrapper

def load_expenses():
    if not os.path.exists("expenses.json"):
        return []
    try:
        with open("expenses.json", "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_expenses(expenses):
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=4)

@log_and_time
def add_expense():
    date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if date_input:
        try:
            date_obj = datetime.strptime(date_input, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format.Please use YYYY-MM-DD.")
            return
    else:
        date_obj = datetime.today()

    category = input("Enter category Like(Food, Travel, Shopping, Bills): ").strip().title()
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount.Please enter a number.")
        return

    description = input("Enter description: ").strip()

    expense = {
        "date": date_obj.strftime("%Y-%m-%d"),
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses = load_expenses()
    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


@log_and_time
def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found.")
        return


    total = 0
    print("\n===== All Expenses =====")
    for exp in expenses:
        print(f"{exp['date']} | {exp['category']} | ₹{exp['amount']:.2f} | {exp['description']}")
        total += exp["amount"]
    print("-----------------------------")
    print(f"Total Expenditure: ₹{total:.2f}\n")


@log_and_time
def generate_monthly_summary():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found.")
        return

    month_year = input("Enter month and year (MM YYYY): ").strip().split()   #12 2025-["12","2025"]
    if len(month_year) != 2:
        print("Please enter both month and year (MM YYYY).")
        return

    month, year = month_year #month="12",year="2025"  #eleven
    try:
        month = int(month)
        year = int(year)
    except ValueError:
        print("Invalid input.Use numbers for month and year.")
        return

    month_name = calendar.month_name[month]
    summary = {}

    for exp in expenses:
        exp_date = datetime.strptime(exp["date"], "%Y-%m-%d")
        if exp_date.month == month and exp_date.year == year:
            cat = exp["category"]
            summary[cat] = summary.get(cat, 0) + exp["amount"]

    if not summary:
        print(f"No expenses found for {month_name} {year}.")
        return

    total = sum(summary.values())
    print(f"\n===== Monthly Summary: {month_name} {year} =====")
    for cat, amt in summary.items():
        print(f"{cat}: ₹{amt:.2f}")
    print("--------------------------------------")
    print(f"Total: ₹{total:.2f}")

    filename = f"summary_{month_name}_{year}.json"
    with open(filename, "w") as f:    #f=open(filename,"w")
        json.dump(summary, f, indent=4)
    print(f"Summary exported to '{filename}'\n")

def main():
    while True:
        print("Smart Expense Tracker")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Generate Monthly Summary")
        print("4. Exit")
        print("-------------------------")

        choice = input("Enter your choice: ").strip()

        match choice:
            case "1":
                add_expense()
            case "2":
                view_expenses()
            case "3":
                generate_monthly_summary()
            case "4":
                print("Exit")
                break
            case _:
                print("You entered Invalid choice. Please try again.")
        
        print()

if __name__ == "__main__":
    main()
