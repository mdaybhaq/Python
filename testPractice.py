file_1 = open('text.txt', 'a+')
print(file_1.read())
file_1.write("Ayub is Crazy")
print(file_1.read())
file_1.close()

file_2 = open(r'C:\Users\mdayb\Documents\text1.txt', 'a')
file_2.write("Ayub is a good boy")
file_2.close()

import numpy as np
print("NumPy version:", np.__version__)