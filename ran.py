print("Welcome to BRAIN WRECK😈 ")
while True:
    print("1 easy level ")
    print("2 medium level ")
    print("3 hard level ")
    print("4 exit brain wreck😈 ")
    user_choice = input("What is your choice: ")
    break
secret_word = "break"
trials = 0
if user_choice == "1":
    while True:
        guess = input("What is your guess: ")
        trials = trials + 1
        if guess == secret_word:
            print(f"Congratulations, you figured it out in {trials} guesses")
            break
        else:
            print("You did not get that right,Try again!")