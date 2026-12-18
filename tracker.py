# Laboratory 6 - Installment 7: Remembers and Never Crashes
# Author: Ivan P. Toledo
# A personal expense tracker that remembers expenses and never crashes.


def print_banner():
    """Print the opening banner for the expense tracker."""
    print("=" * 40)
    print(" " * 12 + "EXPENSE TRACKER")
    print(" " * 4 + "Your wallet called. It wants answers.")
    print("=" * 40)


def print_menu():
    """Print the main menu options."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Print the closing goodbye message and footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Ivan P. Toledo | Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for the given subtotal and tax percentage."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a size comment based on the expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user types a valid number and return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from expenses.csv and return them as a list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                if not line.strip():
                    continue
                parts = line.strip().split(",")
                expense = {
                    "item": parts[0],
                    "amount": float(parts[1]),
                    "category": parts[2],
                }
                expenses.append(expense)
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Save every expense record to expenses.csv."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    """Prompt for a cleaned expense, save it, and print its size comment."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower().replace(",", "")

    expense = {
        "item": item,
        "amount": amount,
        "category": category,
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every recorded expense in a numbered list formatted as currency."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return

    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Calculate and display expense count, subtotal, tax, grand total, and budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    over_budget = total > budget

    print(f"  Expenses:     {count}")
    print(f"  Subtotal:     ${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):  ${tax:.2f}")
    print(f"  Grand total:  ${total:.2f}")

    if over_budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Load saved expenses, run setup, and drive the main menu loop."""
    print_banner()
    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer(name)


main()
