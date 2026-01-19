import random

#generate a random number  between 1 and 100
random = random.randint(1,101)

count = 0
guess = -99
while (guess != random):
    # Get the user's guess
    guess = (int) (input("Enter your guess between 1 and 100:"))
    if guess < random:
        print("higher")
    elif guess > random:
        print("lower")
    else:
        print("you guessed it!")
        break
    count = count + 1

#end of while loop

print("you took " + str(count) + "steps to guess the number")

