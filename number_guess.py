import random
secret_number = random.randint(1, 100)
print(secret_number)  # For testing purposes, you can remove this line in production
attempts = 0
while True:
    guess = int(input("Guess the number between 1 and 100: "))
    attempts += 1
    if guess < secret_number:
        print("number guessed is less than the secret number! Try again.")
    elif guess > secret_number:
        print("number guessed is greater than the secret number! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {secret_number} in {attempts} attempts.")
        break