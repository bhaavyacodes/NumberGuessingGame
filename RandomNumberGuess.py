import random
num = random.randint(0,100)
attempt = 0

while True:
    try:
       guess = int(input("Guess the number between 0 and 100: "))
    except ValueError:
        print("Invalid input! Please enter a valid whole number.")
        continue
    attempt+=1
    if guess < num:
        print ("Too low!")
    elif guess > num:
        print ("Too high!")
    else:
        print ("Correct! It took you",attempt,"guesses.")
        break