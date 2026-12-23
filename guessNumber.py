import random
import art1 
computer= random.randint(1,101)

def hard():
    #game_over=True
    print(art1.guess)
    print("Computer is thinking of a number!! : ")
    life = 5
    print(f"Total lives {life}")
    while True:
        
        #print(f"You have total of {life} life left .")
        #print("Computer number", computer)
        user_guess=int(input("Guess your number : "))
        difference = abs(user_guess - computer)

        if difference > 80:
            print("Extremely far!")

        elif difference > 60:
            print("Too far!")

        elif difference > 40:
            print("Very far!")

        elif difference > 30:
            print("Far!")

        elif difference > 20:
            print("Getting warmer!")

        elif difference > 15:
            print("A little closer!")

        elif difference > 10:
            print("Quite close!")

        elif difference > 7:
            print("Very close!")

        elif difference > 5:
            print("Almost there!")

        elif difference > 3:
            print("Extremely close!")

        elif difference > 1:
            print("Just a few steps away!")

        elif difference == 1:
            print("Only 1 number away!")

        else:
            print("\nCorrect! You guessed the number!")
            print(f"Your remaining lives: {life}")
            break

        
        life -= 1

        print(f"Your remaining lives: {life}")

        if life == 0:
            print("\nGAME OVER!")
            print(f"The correct number was {computer}")
            break

def easy():
    #game_over=True
    print("Computer is thinking of a number : ")
    life = 10
    print(f"Total lives {life}")
    while True:
        
        #print(f"You have total of {life} life left .")
        #print("Computer number", computer)
        user_guess=int(input("Guess your number : "))
        difference = abs(user_guess - computer)

        if difference > 80:
            print("Extremely far!")

        elif difference > 60:
            print("Too far!")

        elif difference > 40:
            print("Very far!")

        elif difference > 30:
            print("Far!")

        elif difference > 20:
            print("Getting warmer!")

        elif difference > 15:
            print("A little closer!")

        elif difference > 10:
            print("Quite close!")

        elif difference > 7:
            print("Very close!")

        elif difference > 5:
            print("Almost there!")

        elif difference > 3:
            print("Extremely close!")

        elif difference > 1:
            print("Just a few steps away!")

        elif difference == 1:
            print("Only 1 number away!")

        else:
            print("\nCorrect! You guessed the number!")
            print(f"Your remaining lives: {life}")
            break

        
        life -= 1

        print(f"Your remaining lives: {life}")

        if life == 0:
            print("\nGAME OVER!")
            print(f"The correct number was {computer}")
            break
while True:
    print("Welcome to number guess game!")
    mode=input("Enter 'hard' or 'easy' to play : ")
    if mode=="hard":
        hard()
    elif mode=="easy":
        easy()
    else:
        print("You entered wrong !")
