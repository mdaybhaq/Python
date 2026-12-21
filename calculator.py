string = "My Name is Md Ayubul Haque"

upper = 0
lower = 0
numeric = 0
special = 0
spaces = 0

for i in string:
    if i.isupper():
        upper += 1

    elif i.islower():
        lower += 1

    elif i.isdigit():
        numeric += 1

    elif i.isspace():
        spaces += 1

    else:
        special += 1

print("Original String:", string)
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
print("Numeric values:", numeric)
print("Special characters:", special)
print("Spaces:", spaces)