# Calculator
# Asks for two numbers and an operation, prints the answer,
# and keeps going until you choose to stop.


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def get_number(message):
    """Keep asking until the user types a valid number."""
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("That is not a number. Try again.")


def get_operation():
    """Keep asking until the user picks one of the four operations."""
    while True:
        operation = input("Operation (+, -, *, /): ").strip()
        if operation in ("+", "-", "*", "/"):
            return operation
        print("Please type +, -, * or /.")


def calculate(a, operation, b):
    if operation == "+":
        return add(a, b)
    elif operation == "-":
        return subtract(a, b)
    elif operation == "*":
        return multiply(a, b)
    else:
        return divide(a, b)


def main():
    print("Calculator")

    while True:
        a = get_number("First number: ")
        operation = get_operation()
        b = get_number("Second number: ")

        if operation == "/" and b == 0:
            print("You cannot divide by zero.")
        else:
            print("Answer:", calculate(a, operation, b))

        again = input("Another one? (y/n): ").strip().lower()
        if again != "y":
            print("Bye!")
            break


if __name__ == "__main__":
    main()
