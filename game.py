import random

def guessing_game():
    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print("Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts. Good luck!\n")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid number.\n")
            continue

        attempts += 1
        remaining = max_attempts - attempts

        if guess < number:
            print(f"Too low! {remaining} attempts remaining.\n")
        elif guess > number:
            print(f"Too high! {remaining} attempts remaining.\n")
        else:
            print(f"Correct! You guessed it in {attempts} attempts!")
            return

    print(f"Game over! The number was {number}.")

guessing_game()
