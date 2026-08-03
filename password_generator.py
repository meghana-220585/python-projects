choice="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+"
password=""
length=int(input("enter the length of password:"))
for i in range(length):
    import random
    password+=random.choice(choice)
print(f"your generated password is:{password}")
