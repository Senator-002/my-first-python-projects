# Number Guessing Game - my first Python project
import random

secret = random.randint(1, 70)   # the computer picks a number from 1 to 70
tries = 0

print("I'm thinking of a number between 1 and 70.")

while True:
    guess = int(input("Your guess: "))
    tries = tries + 1

    if guess < secret:
        print("Too low, try again.")
    elif guess > secret:
        print("Too high, try again.")
    else:
        print(f"Correct! You got it in {tries} tries.")
        break
