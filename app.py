
import math
from datetime import datetime

history = []

def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero!")
    return a / b

def power(a, b):
    return a ** b

def square_root(a):
    if a < 0:
        raise ValueError("Cannot calculate square root of a negative number.")
    return math.sqrt(a)

def show_history():
    if not history:
        print("\nNo calculation history available.")
        return

    print("\n----- CALCULATION HISTORY -----")
    for item in history:
        print(item)

def main():
    while True:
        print("\n========== SMART CALCULATOR ==========")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Show History")
        print("8. Exit")

        choice = input("\nChoose an operation (1-8): ")

        if choice == "8":
            print("Thank you for using Smart Calculator!")
            break

        if choice == "7":
            show_history()
            continue

        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice! Try again.")
            continue

        try:
            num1 = get_number("Enter first number: ")

            if choice == "6":
                result = square_root(num1)
                operation = f"√{num1}"

            else:
                num2 = get_number("Enter second number: ")

                if choice == "1":
                    result = addition(num1, num2)
                    operation = f"{num1} + {num2}"

                elif choice == "2":
                    result = subtraction(num1, num2)
                    operation = f"{num1} - {num2}"

                elif choice == "3":
                    result = multiplication(num1, num2)
                    operation = f"{num1} × {num2}"

                elif choice == "4":
                    result = division(num1, num2)
                    operation = f"{num1} ÷ {num2}"

                elif choice == "5":
                    result = power(num1, num2)
                    operation = f"{num1} ** {num2}"

            print("\nResult:", result)

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            history.append(f"{timestamp} | {operation} = {result}")

        except (ValueError, ZeroDivisionError, OverflowError) as error:
            print("Error:", error)

if __name__ == "__main__":
    main()
