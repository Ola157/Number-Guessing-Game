import random

from art import logo

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5

def check_answer(guess, actual_answer, turn):
    if guess == actual_answer:
        print(f"You got it! The answer was {actual_answer}")
    elif guess > actual_answer:
        print("Too High.")
        return turn -1
    else:
        print("Too Low.")
        return turn - 1

def set_difficulty():
    level = input("Choose a difficulty. Type 'easy' or 'hard': ")
    if level == "hard":
        return HARD_LEVEL_TURNS
    else:
        return EASY_LEVEL_TURNS

def play_game():
    answer = random.randint(1, 100)
    print(logo)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    turns = set_difficulty()

    user_guess = 0
    while answer != user_guess:
        print(f"You have {turns} attempts remaining to guess the number.")
        user_guess = int(input("Make a guess: "))
        turns = check_answer(user_guess, answer, turns)
        if turns == 0:
            print("You've run out of guesses, you lose.")
            return
        elif user_guess != answer:
            print("Guess again.")

play_game()