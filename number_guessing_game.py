import random


def play_guessing_game(low=1, high=100):
    """Run a simple number guessing game between low and high."""
    secret = random.randint(low, high)
    attempts = 0
    print(f"Guess the number between {low} and {high}!")

    while True:
        guess = int(input("Your guess: "))
        attempts += 1
        if guess < secret:
            print("Too low! Try again.")
        elif guess > secret:
            print("Too high! Try again.")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break


if __name__ == "__main__":
    play_guessing_game()
