# Guessing Game
# The computer generates a random number between 1 and 100.
# The user tries to guess it within limited attempts.

import random

LEADERBOARD_FILE = "leaderboard.txt"


def choose_difficulty():
    print("\nChoose difficulty level:")
    print("1. Easy - 10 tries")
    print("2. Medium - 7 tries")
    print("3. Hard - 5 tries")

    difficulty = input("Enter difficulty level: ").lower()

    if difficulty == "1" or difficulty == "easy":
        return 10
    elif difficulty == "2" or difficulty == "medium":
        return 7
    elif difficulty == "3" or difficulty == "hard":
        return 5
    else:
        print("Invalid choice. Defaulting to Easy.")
        return 10


def give_hint(number):
    if number % 2 == 0:
        print("Hint: The number is divisible by 2.")
    elif number % 3 == 0:
        print("Hint: The number is divisible by 3.")
    elif number % 5 == 0:
        print("Hint: The number is divisible by 5.")
    else:
        print("Hint: The number is not divisible by 2, 3, or 5.")


def save_score(player_name, score):
    with open(LEADERBOARD_FILE, "a") as file:
        file.write(f"{player_name},{score}\n")


def show_leaderboard():
    leaderboard = []

    try:
        with open(LEADERBOARD_FILE, "r") as file:
            for line in file:
                name, score = line.strip().split(",")
                leaderboard.append((name, int(score)))
    except FileNotFoundError:
        print("\nNo leaderboard yet.")
        return

    leaderboard.sort(key=lambda x: x[1], reverse=True)

    print("\nLeaderboard:")
    for position, player in enumerate(leaderboard, start=1):
        print(f"{position}. {player[0]} - {player[1]} points")


while True:
    number_to_guess = random.randint(1, 100)
    max_attempts = choose_difficulty()

    player_name = input("\nEnter your name: ")

    wrong_tries = 0
    won = False

    print("\nI have chosen a number between 1 and 100.")

    for attempt in range(1, max_attempts + 1):
        try:
            guess = int(input(f"\nAttempt {attempt}/{max_attempts}: Enter your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess < number_to_guess:
            print("Too Low!")
            wrong_tries += 1
        elif guess > number_to_guess:
            print("Too High!")
            wrong_tries += 1
        else:
            print("Correct! You guessed the number!")
            won = True
            score = max_attempts - attempt + 1
            save_score(player_name, score)
            break

        remaining_attempts = max_attempts - attempt
        print(f"You have {remaining_attempts} attempts left.")

        if wrong_tries == 3:
            give_hint(number_to_guess)

    if not won:
        print(f"\nGame Over! The correct number was: {number_to_guess}")
        save_score(player_name, 0)

    show_leaderboard()

    play_again = input("\nDo you want to play again? yes/no: ").lower()

    if play_again != "yes":
        print("Thanks for playing! Goodbye!")
        break