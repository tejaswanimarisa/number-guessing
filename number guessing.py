import random

secret_number = random.randint(1, 50)
attempts = 5

print("=== Number Guessing Game ===")
print("Guess the number between 1 and 50.")
print("You have 5 attempts.")

while attempts > 0:
    guess = int(input("Enter your guess: "))

    if guess == secret_number:
        print("🎉 Congratulations! You guessed the number!")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

    attempts -= 1
    print("Attempts left:", attempts)

if attempts == 0:
    print("😢 Game Over!")
    print("The correct number was:", secret_number)