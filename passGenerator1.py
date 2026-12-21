import random
alphabets = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]
symbols = [
    '!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
    '-', '_', '=', '+', '[', ']', '{', '}', '\\', '|',
    ';', ':', "'", '"', ',', '.', '<', '>', '/', '?',
    '`', '~'
]
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

print("Welcome to my Password Generator!! ")
nr_letters=int(input("How many letters do you want in your Password : "))
nr_symbols=int(input("How many symbols do you want in your Password : "))
nr_numbers=int(input("How many numbers do you want in your Password : "))

#Hard    Level
password_list=[]
for char in range (1,nr_letters+1): #4 char password
    password_list.append(random.choice(alphabets))
for char in range (1,nr_symbols+1): #4 char password
    password_list.append(random.choice(symbols))
for char in range (1,nr_numbers+1): #4 char password
    password_list.append(random.choice(numbers))
print(password_list)
random.shuffle(password_list)
print(password_list)
password=""

for char in password_list:
    password+=char
print("Your Password is : ", password)