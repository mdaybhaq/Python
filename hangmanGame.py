
import tkinter as tk
import random
from tkinter import messagebox

# Original word list
word_list = ["audacity", "horse", "camel"]

# Game variables
lives = 6
chosen_word = ""
correct_letters = []

# Hangman stages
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

# Initialize main window
root = tk.Tk()
root.title("Hangman Game")
root.geometry("600x650")
root.configure(bg="#171923")
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="HANGMAN",
    font=("Arial", 30, "bold"),
    bg="#171923",
    fg="#F6C453"
)
title.pack(pady=15)

# Hangman drawing
hangman_label = tk.Label(
    root,
    text="",
    font=("Courier New", 15, "bold"),
    bg="#171923",
    fg="#FFFFFF",
    justify="left"
)
hangman_label.pack(pady=10)

# Lives display
lives_label = tk.Label(
    root,
    text="Lives: 6",
    font=("Arial", 16, "bold"),
    bg="#171923",
    fg="#FF6464"
)
lives_label.pack(pady=10)

# Word display
word_label = tk.Label(
    root,
    text="",
    font=("Arial", 28, "bold"),
    bg="#171923",
    fg="#FFFFFF"
)
word_label.pack(pady=20)

# Message display
message_label = tk.Label(
    root,
    text="Guess a letter!",
    font=("Arial", 14),
    bg="#171923",
    fg="#A0AEC0"
)
message_label.pack(pady=10)

# Keyboard frame
keyboard_frame = tk.Frame(root, bg="#171923")
keyboard_frame.pack(pady=15)

# Store buttons
letter_buttons = {}

# Update word display
def update_word():
    display = ""

    for letter in chosen_word:
        if letter in correct_letters:
            display += letter + " "
        else:
            display += "_ "

    word_label.config(text=display)


# Handle letter guessing
def check_letter(guess):

    global lives

    if lives == 0 or "_" not in word_label["text"]:
        return

    letter_buttons[guess].config(
        state="disabled",
        bg="#4A5568"
    )

    if guess in chosen_word:

        correct_letters.append(guess)
        message_label.config(
            text="Correct guess!",
            fg="#48BB78"
        )

    else:

        lives -= 1

        message_label.config(
            text="Wrong guess!",
            fg="#FC8181"
        )

    # Update game interface
    update_word()

    lives_label.config(text=f"Lives: {lives}")

    hangman_label.config(text=stages[lives])

    # Check winning condition
    if "_" not in word_label["text"]:

        message_label.config(
            text="YOU WIN!",
            fg="#48BB78"
        )

        disable_buttons()

    # Check losing condition
    elif lives == 0:

        message_label.config(
            text=f"YOU LOSE! Word was: {chosen_word}",
            fg="#FC8181"
        )

        disable_buttons()


# Disable all keyboard buttons
def disable_buttons():

    for button in letter_buttons.values():
        button.config(state="disabled")


# Restart game
def restart_game():

    global lives, chosen_word, correct_letters

    lives = 6
    correct_letters = []
    chosen_word = random.choice(word_list)

    lives_label.config(text="Lives: 6")
    hangman_label.config(text=stages[6])

    message_label.config(
        text="Guess a letter!",
        fg="#A0AEC0"
    )

    update_word()

    for letter, button in letter_buttons.items():
        button.config(
            state="normal",
            bg="#2D3748"
        )


# Create alphabet buttons
alphabet = "abcdefghijklmnopqrstuvwxyz"

for i, letter in enumerate(alphabet):

    button = tk.Button(
        keyboard_frame,
        text=letter.upper(),
        font=("Arial", 12, "bold"),
        width=4,
        height=2,
        bg="#2D3748",
        fg="white",
        activebackground="#F6C453",
        command=lambda l=letter: check_letter(l)
    )

    button.grid(
        row=i // 7,
        column=i % 7,
        padx=4,
        pady=4
    )

    letter_buttons[letter] = button


# Restart button
restart_button = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 13, "bold"),
    bg="#F6C453",
    fg="#171923",
    width=20,
    height=2,
    command=restart_game
)

restart_button.pack(pady=20)


# Start first game
chosen_word = random.choice(word_list)
hangman_label.config(text=stages[6])
update_word()

# Run application
root.mainloop()
