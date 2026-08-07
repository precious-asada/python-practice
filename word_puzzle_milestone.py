print("Welcome to BRAIN WRECK😈 ")
secret_word = "break"
trials = 0
while True:
    guess = input("What is your guess: ")
    trials = trials + 1
    if guess == secret_word:
        print(f"Congratulations, you figured it out in {trials} guesses")
        break
    else:
        print("You did not get that right,Try again!")