# Expense Tracker - Installment 6: every job a function


def print_banner():
    """Display the opening banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tTrack your expenses easily")
    print("=" * 40)


def print_menu():
    """Display the four menu choices."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Say goodbye and show the program credits."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Janrie Euhann Oasan  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message based on the size of the expense."""
    if amount > 200:
        return "Huge expense - are you sure?"
    if amount > 100:
        return "Big expense."
    if amount > 50:
        return "Moderate expense."
    return "Small expense."


def add_expense(expenses):
    """Ask for one expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))


def show_expenses(expenses):
    """List the expenses in the order they were added."""
    if not expenses:
        print("  No expenses yet.")
    count = 0
    for expense in expenses:
        count += 1
        item = expense["item"]
        category = expense["category"]
        amount = expense["amount"]
        print(f"  {count}. {item} ({category}):\t${amount}")


def show_total(expenses, tax_percent, budget):
    """Print the totals with tax and compare them with the budget."""
    subtotal = 0.0
    count = len(expenses)
    for expense in expenses:
        subtotal += expense["amount"]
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
    """Set up the tracker and run the menu until the user exits."""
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
