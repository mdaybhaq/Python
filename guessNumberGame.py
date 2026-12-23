from random import randint

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5

turns=0


def check_answer(user_guess,actual_guess,turns):
    """Checks answer against guess , returns the number of turns remaining"""
    if user_guess > actual_guess:
        print("Too High.")
        return turns-1
    elif user_guess< actual_guess:
        print("Too Low")
        return turns-1
    else :
        print(f"You got it !  The answer was {actual_guess}")


def set_difficulty():
    level = input("Choose a difficulty . Type 'easy' or 'hard' : ")
    if level == "easy":
        return EASY_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS

def game():
    print("Welcome to the number Guess Game ! : ")

    print("Welcome to the Number Guessing Game !")
    print("I'm thinking of a number between 1 and 100.")
    answer = randint(1,100)
    print(answer)

    turns = set_difficulty()
    guess =0

    while guess !=answer:
        print(f"You have {turns} attempts remaining to guess the number . ")

        guess=int(input("Make a guess : "))

        turns = check_answer(guess,answer,turns)
        if turns ==0:
            print("You are run out of life.")
            return
game()


