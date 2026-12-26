#!/usr/bin/env python3
"""Simple console-based "Hello World" program - no GUI libraries needed."""

def main():
    print("Hello, World!")
    name = input("What's your name? ").strip()
    if name:
        print(f"Nice to meet you, {name}!")
    else:
        print("No name provided. Have a great day!")

if __name__ == "__main__":
    main()