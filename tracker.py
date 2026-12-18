# Laboratory 6 - Installment 6: Every Job a Function
# Author: Ivan P. Toledo
# A personal expense tracker organized into functions.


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
    print("Made by: Ivan P. Toledo | Installment 6")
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


def add_expense(expenses):
    """Prompt for a new expense, append it to the list, and print its size comment."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category,
    }
    expenses.append(expense)
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every recorded expense in a numbered list."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return

    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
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
    print(f"  Subtotal:     ${subtotal}")
    print(f"  Tax ({tax_percent}%):  ${tax}")
    print(f"  Grand total:  ${total}")

    if over_budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Run the expense tracker setup and main menu loop."""
    print_banner()

    name = input("\nWhat's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")

    expenses = []
    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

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
