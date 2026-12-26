#!/usr/bin/env python3
"""A simple command-line calculator."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def main():
    print("Simple Calculator")
    print("Operations: + (add), - (subtract), * (multiply), / (divide)")
    print("Type 'q' to quit\n")

    while True:
        user_input = input("Enter expression (e.g. 3 + 5) or 'q' to quit: ").strip()

        if user_input.lower() == "q":
            print("Goodbye!")
            break

        if not user_input:
            continue

        parts = user_input.split()
        if len(parts) != 3:
            print("Invalid input. Format: <number> <operator> <number>\n")
            continue

        left, operator, right = parts
        if operator not in OPERATIONS:
            print(f"Unknown operator: {operator}\n")
            continue

        try:
            num1 = float(left)
            num2 = float(right)
        except ValueError:
            print("Numbers must be numeric values\n")
            continue

        try:
            result = OPERATIONS[operator](num1, num2)
            print(f"Result: {result}\n")
        except ValueError as exc:
            print(f"Error: {exc}\n")


if __name__ == "__main__":
    main()
