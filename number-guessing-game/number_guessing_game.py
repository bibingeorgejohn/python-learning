#!/usr/bin/env python3

import random
import sys

def guess_the_number():
    """Run the number guessing game."""
    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print("Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it.")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print(f"Too low! Attempt {attempts} of {max_attempts}.")
            elif guess > secret_number:
                print(f"Too high! Attempt {attempts} of {max_attempts}.")
            else:
                print(f"Congratulations! You guessed the number {secret_number} in {attempts} attempts!")
                return
        except ValueError:
            print("Please enter a valid number.")

    print(f"Sorry, you've run out of attempts! The number was {secret_number}.")

if __name__ == "__main__":
    guess_the_number()