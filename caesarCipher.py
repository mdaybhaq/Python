alphabet=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
direction=input("Enter encode or encryption and decode for decryption : ")

def encrypt(original_text,shift_amount):
    cipher_text=""

    for letters in original_text:
        shifted_position=alphabet.index(letters)+shift_amount
        cipher_text+=alphabet[shifted_position]
    print(f"Here is the encoded text : {cipher_text}")

def decrypt(decrypted_text,shifted_amount):
    dicipher_text=""

    for letters in decrypted_text:
        shifted_position=alphabet.index(letters)-shifted_amount
        dicipher_text+=alphabet[shifted_position]
    print(f"Here is the decoded text : {dicipher_text}")
if direction=="encode":
    text = input("Enter your text : ")
    shift=int(input("Enter the shift number : "))
    encrypt(original_text=text,shift_amount=shift)
elif direction=="decode":
    d_text = input("Enter your text : ")
    shift=int(input("Enter the shift number : "))
    decrypt(decrypted_text=d_text,shifted_amount=shift)
else:
    print("Invalid Entry!!")