import random #to let compute pick random number

print("Welcome to the number guessing game!")
print("I am thinking of a number between 1 and 100")
#step 1:Computer picks a random number
secret_number = random.randint(1,100)
#step 2:Keep asking until the user guesses right
while True:
    #Take user input and convert it to an integer
    guess = int(input("Enter the guess:"))

    if guess<secret_number:
        print("Too low!Try Again.")
    elif guess>secret_number:
        print("Too high!Try again.")
    else:
        print("correct!You guessed it!")
        break#Exit the loop when guessed  correctly
    