expenses = [] #creates an empty list to store expenses

def add_expense():
    print("\n--- Add an Expense ---")

    description = input("Enter the description of the expense: ")
    category = input("Enter the category of the expense: ")

    try:
        amount = float(input("Enter the amount: Rs."))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    
    except ValueError:
        print("Please enter a valid number.")
        return
    
    expense = {
        "description": description,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    print("Expense added successfully.")

def view_expenses():
    print("\n--- All Expenses ---")
    
    if not expenses:
        print("No expenses have been added.")
        return
    
    for number, expense in enumerate(expenses, start=1):
        print(
            f"{number}. "
            f"{expense['description']} | "
            f"{expense['category']} | "
            f"Rs.{expense['amount']:.2f}"   
        )

def view_total():
    print("\n--- Total Spending ---")

    total = sum(expense['amount'] for expense in expenses)
    print(f"Total amount spent: Rs.{total:.2f}")

def show_menu():
    print("\n==== PERSONAL EXPENSE TRACKER ====")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. View total spending")
    print("4. Exit")

def main():
    while True:
        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        
        elif choice == "2":
            view_expenses()

        elif choice == "3":
            view_total()
        
        elif choice == "4":
            print("Thank you for using Expense Tracker.")
            
            break
        
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")
        
if __name__ == "__main__":
    main()