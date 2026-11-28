import random

# This tool lets the user add, view, and remove tasks from a changing list.
def todo_list():
    tasks = []

    while True:
        print("\n--- To-Do List ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            task = input("Enter your task: ").strip()
            if task:
                tasks.append(task)
                print(f"Task added: {task}")
            else:
                print("Please enter a task.")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your to-do list is empty.")
            else:
                print("\nYour tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("There are no tasks to remove.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")
                try:
                    task_number = int(input("Enter the task number to remove: "))
                    if 1 <= task_number <= len(tasks):
                        removed_task = tasks.pop(task_number - 1)
                        print(f"Removed: {removed_task}")
                    else:
                        print("That task number is not on the list.")
                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            print("Returning to the main menu.")
            break

        else:
            print("Please choose an option from 1 to 4.")


# This tool performs basic arithmetic on two numbers.
def calculator():
    print("\n--- Simple Calculator ---")

    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))

        print("Choose an operation:")
        print("+  Addition")
        print("-  Subtraction")
        print("*  Multiplication")
        print("/  Division")

        operation = input("Enter operation (+, -, *, /): ")

        if operation == "+":
            result = first + second
        elif operation == "-":
            result = first - second
        elif operation == "*":
            result = first * second
        elif operation == "/":
            if second == 0:
                print("You cannot divide by zero.")
                return
            result = first / second
        else:
            print("That is not a valid operation.")
            return

        print(f"Result: {result}")

    except ValueError:
        print("Please enter valid numbers.")


# This game uses a loop and conditions to help the user guess a secret number.
def guessing_game():
    print("\n--- Number Guessing Game ---")
    secret_number = random.randint(1, 10)
    attempts = 0

    while True:
        guess_text = input("Guess a number between 1 and 10 (or q to quit): ")

        if guess_text.lower() == "q":
            print(f"The secret number was {secret_number}.")
            break

        try:
            guess = int(guess_text)
        except ValueError:
            print("Please enter a whole number or q.")
            continue

        if guess < 1 or guess > 10:
            print("Please choose a number from 1 to 10.")
        else:
            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Correct! You guessed it in {attempts} tries.")
                break


# Main menu: keep showing the menu until the user chooses to quit.
def main():
    print("Welcome to my Personal Mini-Toolkit!")

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. To-Do List")
        print("2. Simple Calculator")
        print("3. Number Guessing Game")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            todo_list()
        elif choice == "2":
            calculator()
        elif choice == "3":
            guessing_game()
        elif choice == "4":
            print("Thank you for using my mini-toolkit. Goodbye!")
            break
        else:
            print(f"'{choice}' is not a valid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
