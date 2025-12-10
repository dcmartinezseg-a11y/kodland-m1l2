import random
elements="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
pass_sizes = int(input("introduca la cantidad de elementos que va a tener su contraseña"))
password = ""
for i in range(pass_sizes):
    password += random.choice(elements)
print(password)