try:
    import string 
    import random

    s1= string.ascii_lowercase
    s2= string.ascii_uppercase
    s3= string.digits 
    s4= string.punctuation
   
    pass_len = int(input("enter length of the password:\n"))
    s = []
    s.extend(list(s1))
    s.extend(list(s2))
    s.extend(list(s3))
    s.extend(list(s4))
  


    random.shuffle(s)
 
    print("your password is:")
    print("".join(s[0:pass_len]))

except ValueError:
    print("enter a valid integer input ")
    