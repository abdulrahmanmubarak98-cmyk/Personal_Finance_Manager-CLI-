from storage import save_data, load_data


def get_valid_amount(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. please enter a number")


incomes, expenses = load_data()
while True:
    print("1. Add Income")
    print("2. View Incomes")
    print("3. Add Expense")
    print("4. View Expense")
    print("5. View Summary")
    print("6. Exit")

    choice = input("Select an option(1/2/3/4/5/6): ")

    if choice == "1":
        amount = get_valid_amount("Enter amount: ")
        source = input("Enter source: ")

        income = {"amount": amount, "source": source}
        incomes.append(income)
        save_data(incomes, expenses)
        print(incomes)

    elif choice == "2":
        if not incomes:
            print("No incomes recorded")
        else:
            print("---Income List---")
            for index, income in enumerate(incomes, start=1):
                print(
                    f"{index}. Amount: {income['amount']} | Source:{income['source']}"
                )

    elif choice == "3":
        amount = get_valid_amount("Enter expense amount: ")
        category = input("Enter expense category: ")

        expense = {"amount": amount, "category": category}
        expenses.append(expense)
        save_data(incomes, expenses)
        print(expenses)

    elif choice == "4":
        if not expenses:
            print("No expenses recorded.")
        else:
            print("----Expense List---")
            for index, expense in enumerate(expenses, start=1):
                print(
                    f"{index}. Amount: {expense['amount']} | Category: {expense['category']}"
                )
    elif choice == "5":
        total_income = 0
        for income in incomes:
            total_income += income["amount"]

        total_expense = 0
        for expense in expenses:
            total_expense += expense["amount"]

        balance = total_income - total_expense

        print("\n--- Financial Summary---")
        print(f"Total Income: {total_income}")
        print(f"Total Expense: {total_expense}")
        print(f"Balance: {balance}")
    elif choice == "6":
        print("Goodbye, Have a nice day")
        break

    else:
        print("invalid option!")
