import random

a = random.randint(0, 100)
guess = 0

while True:
    b = int(input("Guess a number between 0 and 100: "))
    guess += 1

    if b < a:
        print("Your number is less than the random number.")

    elif b > a:
        print("Your number is greater than the random number.")

    else:
        print("🎉 Yay! You guessed it!")
        print("Number of guesses:", guess)
