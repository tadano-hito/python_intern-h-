def fizzbuzz(n):
    """Prints FizzBuzz sequence from 1 to n."""
    for i in range(1, n+1):
        if i % 15 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

def multiplication_table(num):
    """Prints multiplication table for a given number from 1 to 10."""
    for i in range(1, 11):
        print(f"{num} * {i} = {num * i}")

def guessing_game(secret=7):
    """Runs a number guessing game."""
    x = 0
    while x != secret:
        x = int(input("Guess the number: "))
        if x < secret:
            print("Too low!")
        elif x > secret:
            print("Too high!")
        else:
            print("Congratulations! You guessed it.")

def add_expense(expenses, name, amount):
    """Adds a new expense and returns confirmation message."""
    expenses[name] = amount
    output = f"{name} has been added with amount {amount}"
    return output

def update_expense(expenses, name, amount):
    """Updates an existing expense and returns confirmation message."""
    if name in expenses:
        expenses[name] = amount
        output = f"{name} has been updated with amount {amount}"
    else:
        output = f"{name} is not found"
    return output

def delete_expense(expenses, name):
    """Deletes an expense and returns confirmation message."""
    if name in expenses:
        expenses.pop(name)
        output = f"{name} has been deleted"
    else:
        output = f"{name} is not found"
    return output

def display_expenses(expenses):
    """Prints all expenses."""
    if expenses:
        for name, amount in expenses.items():
            print(f"{name} : {amount}")
    else:
        print("Please add some expenses.")

def total_balance(expenses):
    """Calculates and prints total of all expenses."""
    total = 0
    for amount in expenses.values():
        total += amount
    print(f"Total Expenses: {total}")

def is_over_budget(expenses, budget):
    """Returns True if total expenses exceed the budget."""
    total = sum(expenses.values())
    return total > budget

def main():
    expenses ={}
    while True:
        output = "1. FizzBuzz\n2. Multiplication Table\n3. Guessing Game\n4. Add Expense\n5. Update Expense\n6. Delete Expense\n7. View Expenses\n8. Total Balance\n9. Exit"
        print(output)
        choice = int(input("Enter your choice: "))
        if choice == 1:
            fizzbuzz(20)
        elif choice == 2:
            num = int(input("Enter a number: "))
            multiplication_table(num)
        elif choice == 3:
            guessing_game()
        elif choice == 4:
            name = input("Enter expense name: ")
            amount = float(input("Enter expense amount: "))
            print(add_expense(expenses, name, amount))
        elif choice == 5:
            name = input("Enter expense name: ")
            amount = float(input("Enter new amount: "))
            print(update_expense(expenses, name, amount))
        elif choice == 6:
            name = input("Enter expense name: ")
            print(delete_expense(expenses, name))
        elif choice == 7:
            display_expenses(expenses)
        elif choice == 8:
            total_balance(expenses)
        elif choice == 9:
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

main()