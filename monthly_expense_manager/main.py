import json
import os

# Name of the file where expenses are stored
DATA_FILE = "expenses.json"

# Function: Load all saved expenses
def load_expenses():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

# Function: Save expenses back into the file
def save_expenses(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# Function: Add a new expense entry into the selected month
def add_expense(month, category, amount):
    expenses = load_expenses()

    # If month doesn’t exist yet, create a new list for it
    if month not in expenses:
        expenses[month] = []

    expenses[month].append({
        "category": category,
        "amount": amount
    })

    save_expenses(expenses)
    print("\n✅ Expense added successfully!")

# Function: Show all expenses for a specific month
def view_monthly_expenses(month):
    expenses = load_expenses()

    if month not in expenses or len(expenses[month]) == 0:
        print("\n⚠️ No expenses found for this month.")
        return

    print(f"\n📅 Expenses for {month}:")
    total = 0

    for item in expenses[month]:
        print(f"• {item['category']} → ₹{item['amount']}")
        total += item["amount"]

    print(f"\n💰 Total for {month}: ₹{total}")

# Function: Show summary of yearly expenses
def view_yearly_summary():
    expenses = load_expenses()

    if not expenses:
        print("\n⚠️ No expenses recorded yet.")
        return

    print("\n📊 Yearly Summary:")
    yearly_total = 0

    for month, items in expenses.items():
        month_total = sum(i["amount"] for i in items)
        print(f"- {month}: ₹{month_total}")
        yearly_total += month_total

    print(f"\n💵 Grand Total This Year: ₹{yearly_total}")

# Main menu loop
def main():
    while True:
        print("\n====== Monthly Expense Manager ======")
        print("1. Add Expense")
        print("2. View Monthly Expenses")
        print("3. View Yearly Summary")
        print("4. Exit")

        choice = input("\nEnter option number: ")

        if choice == "1":
            month = input("Enter month (e.g., January): ")
            category = input("Enter category (e.g., Food, Rent): ")
            amount = float(input("Enter amount: "))
            add_expense(month, category, amount)

        elif choice == "2":
            month = input("Enter month to view: ")
            view_monthly_expenses(month)

        elif choice == "3":
            view_yearly_summary()

        elif choice == "4":
            print("\n👋 Goodbye!")
            break

        else:
            print("\n❌ Invalid option. Please try again.")

# Run the program
if __name__ == "__main__":
    main()
