secret = 3

guess = int(input("Enter your guess number: "))

while guess != secret:
    print("Wrong guess. Try again")
    guess = int(input("Enter your guess number: "))
print("You guessed the number correct!")