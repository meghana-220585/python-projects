'''import random
num=random.randint(1,100)

while True:
    guess=int(input("enter a guessing number"))
    if num==guess:
        print("wow you guessed correctly")
        break
    else:
        print("please another guess number")
'''

import random
num=random.randint(1,100)
print(num)
while True:
    guess=int(input("enter a guessing number"))
    if num==guess:
        print("wow you guessed correctly")
        break
    elif num<guess:
        print("you guessed greater than num")
    else:
        print("you guessed less than num")