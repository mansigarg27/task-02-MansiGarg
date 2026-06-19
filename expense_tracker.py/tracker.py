from datetime import datetime

expenses = []
budget = 0

def add_expense():
    print("\n----- ADD EXPENSE -----")

    category = input("Enter Category: ")

    try:
        amount = float(input("Enter Amount (₹): "))

        expense = {
            "id": len(expenses) + 1,
            "date": datetime.now().strftime("%d-%m-%Y"),
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        print("\nExpense Added Successfully!")

    except ValueError:
        print("Invalid Input")


def view_expenses():

    if len(expenses) == 0:
        print("\nNo Expenses Found")
        return

    print("\n----- EXPENSE HISTORY -----")

    print("ID\tCategory\tAmount\t\tDate")

    for exp in expenses:
        print(
            f"{exp['id']}\t{exp['category']}\t\t₹{exp['amount']}\t\t{exp['date']}"
        )


def set_budget():
    global budget

    try:
        budget = float(input("\nEnter Monthly Budget (₹): "))
        print("Budget Set Successfully!")

    except ValueError:
        print("Invalid Input")


def budget_status():

    if budget == 0:
        print("\nBudget Not Set Yet")
        return

    total = 0

    for exp in expenses:
        total += exp["amount"]

    remaining = budget - total

    print("\n----- BUDGET STATUS -----")
    print("Budget    : ₹", budget)
    print("Spent     : ₹", total)
    print("Remaining : ₹", remaining)

    if total > budget:
        print("Warning! Budget Exceeded")
    else:
        print("Good! You are within budget")


def category_analysis():

    if len(expenses) == 0:
        print("\nNo Expenses Available")
        return

    category_total = {}

    for exp in expenses:

        category = exp["category"]

        if category in category_total:
            category_total[category] += exp["amount"]
        else:
            category_total[category] = exp["amount"]

    print("\n----- CATEGORY ANALYSIS -----")

    for category, amount in category_total.items():

        bars = int(amount / 100)

        print(f"{category:<15} {'█' * bars} ₹{amount}")


def financial_report():

    if len(expenses) == 0:
        print("\nNo Expenses Available")
        return

    total = 0

    for exp in expenses:
        total += exp["amount"]

    highest = expenses[0]

    for exp in expenses:
        if exp["amount"] > highest["amount"]:
            highest = exp

    score = 100

    if budget > 0 and total > budget:
        score -= 20

    print("\n----- FINANCIAL REPORT -----")

    print("Total Expenses :", "₹" + str(total))
    print(
        "Highest Expense :",
        highest["category"],
        "₹" + str(highest["amount"])
    )

    print("Financial Score :", score, "/100")

    if score >= 80:
        print("Excellent Financial Health")
    elif score >= 60:
        print("Good Financial Health")
    else:
        print("Needs Improvement")


def delete_expense():

    if len(expenses) == 0:
        print("\nNo Expenses Available")
        return

    try:
        expense_id = int(input("Enter Expense ID to Delete: "))

        for exp in expenses:
            if exp["id"] == expense_id:
                expenses.remove(exp)
                print("Expense Deleted Successfully")
                return

        print("Expense ID Not Found")

    except ValueError:
        print("Invalid Input")


while True:

    print("\n")
    print("=" * 40)
    print("   SMART PERSONAL FINANCE TRACKER")
    print("=" * 40)

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Set Budget")
    print("4. Budget Status")
    print("5. Category Analysis")
    print("6. Financial Report")
    print("7. Delete Expense")
    print("8. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        set_budget()

    elif choice == "4":
        budget_status()

    elif choice == "5":
        category_analysis()

    elif choice == "6":
        financial_report()

    elif choice == "7":
        delete_expense()

    elif choice == "8":
        print("\nThank You For Using Expense Tracker!")
        break

    else:
        print("Invalid Choice")