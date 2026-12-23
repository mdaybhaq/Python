
from gamedata import data
import random


def format_data(account):
    account_name = account["name"]
    account_descr = account["description"]
    account_country = account["country"]
    return f"{account_name}, {account_descr}, from {account_country}"


def check_answer(user_guess, a_followers, b_followers):

    if a_followers > b_followers:
        return user_guess == "a"
    else:
        return user_guess == "b"


score = 0
game_should_continue = True

while game_should_continue:
    
    account_a = random.choice(data)
    account_b = random.choice(data)

    while account_a == account_b:
        account_b = random.choice(data)

    print(f"Compare A: {format_data(account_a)}")
    print("vs")
    print(f"Compare B: {format_data(account_b)}")

    guess = input("Who has more followers? Type 'A' or 'B': ").lower()

    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]

    is_correct = check_answer(guess, a_follower_count, b_follower_count)

    if is_correct:
        score += 1
        print("You're right!")
        print(f"Your current score: {score}")
    else:
        print("Sorry, that's wrong.")
        print(f"Your final score: {score}")
        game_should_continue = False
