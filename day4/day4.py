# Conditional operator
apple = 500
price = f"the price of an apple is {apple} dollars" if apple <= 50 else "the apple is too expensive"
print(price)

# FizzBuzz
for i in range(1, 21):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

# Multiplication Table
num = int(input("Enter a number 1 to 10: "))
for i in range(1, 11):
    print(f"{num} * {i} = {num * i}")

# Number Guessing Game
secret = 7
x = 0
while x != secret:
    x = int(input("Guess the number: "))
    if x < secret:
        print("Too low!")
    elif x > secret:
        print("Too high!")
    else:
        print("Congratulations! You guessed it.")


# Expense Tracker
expenses ={}

def add_expense(name, amount):
    expenses[name]= amount
    output = f"{name} has been added with amount {amount}"
    return output

def update_expense(name, amount):
    if name in expenses:
        expenses [name] = amount
        output = f"{name} has been updated with amount {amount}"
    else:
        output= f"{name} is not found"
    return output


def delete_expense(name):
    if name in expenses:
        expenses.pop(name)
        output = f"{name} has been deleted"
    else:
        output = f"{name} is not found"
    return output

def display_expenses():
    if expenses:
        for name, amount in expenses.items():
            print(f"{name} : {amount}")
    else:
        print("Please add some expenses.")
        return

def total_balance():
    total = 0
    for amount in expenses.values():
        total += amount
    print(f"Total Expenses: {total}")


def main():
    while True:
        output = "1. Add Expense\n2. Update Expense\n3. Delete Expense\n4. View Expenses\n5. Total Balance\n6. Exit"
        print(output)
        choice = int(input("Enter your choice: "))
        if choice == 1:
            name = input("Enter expense name: ")
            amount = float(input("Enter expense amount: "))
            print(add_expense(name, amount))
        elif choice == 2:
            name = input("Enter expense name: ")
            amount = float(input("Enter new expense amount: "))
            print(update_expense(name, amount))
        elif choice == 3:
            name = input("Enter expense name: ")
            print(delete_expense(name))
        elif choice == 4:
            display_expenses()
        elif choice == 5:
            total_balance()
        elif choice == 6:
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

main()