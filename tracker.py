# Expense Tracker - Installment 6
# Author: John Vincent Y. Besinga
# Every job lives in its own function; expenses are records in a list.


def print_banner():
    """Print the banner once, at the start."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\t Know where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print()
    print("MAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Say goodbye to the user, then print the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: John Vincent Y. Besinga | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return the size message for an amount."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def add_expense(expenses):
    """Ask for one expense, add it to the list and print its size message."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    record = {"item": item, "amount": amount, "category": category}
    expenses.append(record)
    print(size_message(amount))


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 0
        for expense in expenses:
            number += 1
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")


def show_total(expenses, tax_percent, budget):
    """Print the count, the totals and the budget verdict."""
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
    count = len(expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")
    if total > budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Run the whole tracker."""
    print_banner()
    expenses = []
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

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
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()