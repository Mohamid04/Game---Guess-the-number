# Game - Guess the number

import random
target = random.randint(1, 100)

while True:
    userchoice = int(input("Guess the number between 1 and 100 OR Press Q to quit: "))
    if (userchoice == "Q"):
        break
    if (userchoice < target):
        print("Your number is too small. Try again.")
    
    elif (userchoice == target):
        print("Congratulations! You guessed the number.")
        break
    else:
        print("Your number is too big. Try again.")

print("----- Game Over -----")
