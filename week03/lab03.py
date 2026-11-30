
import random


def generate_mad_lib(adjective, noun, verb):
    return f"One day, a {adjective} {noun} decided to {verb}."


def guessing_game():
    secret_number = random.randint(1, 100)

    while True:
        guess = int(input("Enter your guess: "))

        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print("Correct! You guessed the number!")
            break
