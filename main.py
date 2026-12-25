import csv
import os
from datetime import date, datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"
CATEGORIES = [
    "Food", "Travel", "Shopping", "Bills", "Education",
    "Health", "Entertainment", "Other"
]

def create_file():
    """Create the CSV file with headers if it does not exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Amount", "Category", "Description"])

def add_expense():
    print("\n--- Add Expense ---")
    expense_date = input("Date (YYYY-MM-DD) [press Enter for today]: ").strip()
    if not expense_date:
        expense_date = date.today().isoformat()

    try:
        datetime.strptime(expense_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    try:
        amount = float(input("Amount: ₹"))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid numeric amount.")
        return

    print("\nCategories:")
    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}. {category}")

    try:
        choice = int(input("Choose category number: "))
        if not 1 <= choice <= len(CATEGORIES):
            print("Invalid category choice.")
            return
        category = CATEGORIES[choice - 1]
    except ValueError:
        print("Please enter a category number.")
        return

    description = input("Description: ").strip() or "No description"

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([expense_date, f"{amount:.2f}", category, description])

    print("Expense saved successfully!")

def view_expenses():
    print("\n--- All Expenses ---")
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        print("No expenses recorded yet.")
        return

    print(f"{'No.':<5}{'Date':<14}{'Amount':<13}{'Category':<18}Description")
    print("-" * 75)
    for number, row in enumerate(rows, start=1):
        print(
            f"{number:<5}{row['Date']:<14}"
            f"₹{float(row['Amount']):<12.2f}"
            f"{row['Category']:<18}{row['Description']}"
        )

def show_summary():
    print("\n--- Expense Summary ---")
    totals = defaultdict(float)
    grand_total = 0.0

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            amount = float(row["Amount"])
            totals[row["Category"]] += amount
            grand_total += amount

    if grand_total == 0:
        print("No expenses recorded yet.")
        return

    for category, amount in sorted(totals.items()):
        print(f"{category:<18} ₹{amount:.2f}")
    print("-" * 30)
    print(f"{'Total Spending':<18} ₹{grand_total:.2f}")

def main():
    create_file()
    while True:
        print("\n========== CLI EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Category-wise Summary")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            print("Thank you for using CLI Expense Tracker!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
