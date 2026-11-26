# admend code
import json
expenses = []
try:
    file = open("expense.json", "r")
    expenses = json.load(file)
    file.close()
except:
    expenses = []

def save_expenses():
    file = open("expense.json", "w")
    json.dump(expenses, file, indent=4)
    file.close()

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Total Spending")
    print("5. Spending by Category")
    print("6. Exit")
    try:
        option = int(input("Choose an option: "))
    except:
        print("Invalid option, Please enter a number.")
        continue

    if option == 1:
        print("Add Expense")

        try:
            amount = float(input("Enter expense amount: "))
            if amount <= 0:
                print("Amount must be greater than 0.")
                
        except:
            print("Invalid amount.")
            continue
        category = input("Enter expense category: ").strip()

        if " " in category:
            print("Category cannot contain spaces.")
            continue

        if category == "":
            print("Category cannot be empty.")
            continue

        description = input("Enter expense description: ").strip()

        if " " in description:
            print("Description cannot contain spaces.")
            continue

        if description == "":
            print("desciption cannot be empty.")
            continue

        expense = {
    "amount": amount,
    "category": category,
    "description": description
}
        expenses.append(expense)
        save_expenses()

    elif option == 2:
        print("View Expenses")

        for i, expense in enumerate(expenses, start=1):
            print(f"\nExpense {i}")
            print("Amount:", expense["amount"])
            print("Category:", expense["category"])
            print("Description:", expense["description"])

    elif option == 3:
        print("Delete Expense")

        for i, expense in enumerate(expenses, start=1):
            print(f"Expense {i}: {expense['description']} - {expense['amount']}")

        try: 
            index_delete = int(input("Which expense do you want to delete? "))
        except:
            print("Invalid expense number.")
            continue

        if index_delete >= 1 and index_delete <= len(expenses):
            index_delete = index_delete - 1
            expenses.pop(index_delete)
            save_expenses()
            print("Expense deleted successfully.")
        else:
            print("Invalid expense number.")
    elif option == 4:
        print("Total Spending")

        total = 0
        for expense in expenses:
            total = total + expense["amount"]
        print(f"Total: {total}")
    elif option == 5:
        print("Spending by Category")

        categories = []

        for expense in expenses:
            if expense["category"] not in categories:
                categories.append(expense["category"])

        print("\nAvailable Categories:")

        for i, category in enumerate(categories, start=1):
            print(f"Expense {i}: {category}")

        category = int(input("Enter category number: "))
        category = categories[category - 1]

        total = 0

        for expense in expenses:
            if expense["category"] == category:
                total = total + expense["amount"]

        print(f"{category} Total: {total}")    
    elif option == 6:
        print("Exit")
        break
    else:
        print("Invalid input, try a number.")
    

# test code
# import json

# expenses = []


# # Load saved expenses
# try:
#     file = open("expense.json", "r")
#     expenses = json.load(file)
#     file.close()
# except:
#     expenses = []

 # with open("expense.json", 'w') as file:
    # json.dump()

# def save_expenses():
#     file = open("expense.json", "w")
#     json.dump(expenses, file)
#     file.close()


# def add_expense():
#     try:
#         amount = int(input("Enter expense amount: "))
#     except:
#         print("Invalid amount. Please enter a number.")
#         return

#     category = input("Enter expense category: ")
#     description = input("Enter expense description: ")

#     new_expense = {
#         "amount": amount,
#         "category": category,
#         "description": description
#     }

#     expenses.append(new_expense)
#     save_expenses()

#     print("Expense added successfully.")


# def view_expenses():
#     if len(expenses) == 0:
#         print("No expenses found.")
#         return

#     for number, expense in enumerate(expenses):
#         print(f"Expense {number + 1}")
#         print(f"Amount: {expense['amount']}")
#         print(f"Category: {expense['category']}")
#         print(f"Description: {expense['description']}")
#         print()


# def delete_expense():
#     try:
#         index_delete = int(input("Which expense did you want to delete? "))
#     except:
#         print("Invalid input. Please enter a number.")
#         return

#     if index_delete >= 1 and index_delete <= len(expenses):
#         index_delete = index_delete - 1
#         expenses.pop(index_delete)
#         save_expenses()
#         print("Expense deleted successfully.")
#     else:
#         print("Invalid Number")


# def calculate_total():
#     total = 0

#     for expense in expenses:
#         total += expense["amount"]

#     print(f"Total Spending: {total}")


# def category_total():
#     category = input("What category? ")

#     total = 0

#     for expense in expenses:
#         if expense["category"] == category:
#             total += expense["amount"]

#     print(f"Category Total: {total}")


# def expense_tracker():
#     while True:

#         print("\n===== EXPENSE TRACKER =====")
#         print("1. Add Expense")
#         print("2. View Expenses")
#         print("3. Delete Expense")
#         print("4. Total Spending")
#         print("5. Spending by Category")
#         print("6. Exit")

#         try:
#             option = int(input("Choose an Option: "))
#         except:
#             print("Invalid Input, Please enter a number")
#             continue

#         if option == 1:
#             add_expense()

#         elif option == 2:
#             view_expenses()

#         elif option == 3:
#             delete_expense()

#         elif option == 4:
#             calculate_total()

#         elif option == 5:
#             category_total()

#         elif option == 6:
#             print("Exit")
#             break

#         else:
#             print("Invalid Option")


# expense_tracker()