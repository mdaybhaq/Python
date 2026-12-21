word_list=["audacity","horse","camel"]
import random
lives=6
stages = [
'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''',
'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''',
'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''',
'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''',
'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''',
'''
  +---+
  |   |
  O   |
      |
      |
      |
=========''',
'''
  +---+
  |   |
      |
      |
      |
      |
========='''
]
chosen_word=random.choice(word_list)
placeholder = ""

for position in range(len(chosen_word)):
    placeholder+="_"
print(placeholder)
game_over= False

correct_letters=[]

while not game_over:
    guess=input("Enter a letter : ").lower()
    display=""
    for letter in chosen_word:
        if letter==guess:
``            display+=letter
            correct_letters.append(guess)
        elif letter in correct_letters: #To keep previously guessed correct letters visible in their original positions
            display+=letter
        else:
            display+="_"
    print(display)

    if guess not in chosen_word:
        lives-=1
        print("Lives Remaining", lives)
        if lives==0:
            game_over=True
            print("You Lose")
    if "_" not in display:
        game_over=True
        print("You Win")

    print(stages[lives])
        
     


