# Guss the number

import random

target = random.randint(1, 100)

while True:
    userChoice = input("Guess the target or Quit(q) : ")
    if(userChoice == "q"):
        break

    userChoice = int(userChoice)
    if(userChoice == target):
        print("success : Correct Guess!!")
        break
    elif(userChoice < target):
        print("your number was too small. Take a bigger guess..")
    else:
        print("your number was too big. Take a smaller guess..")

print("--------GAME OVER----------")