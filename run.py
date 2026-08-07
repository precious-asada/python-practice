user_choice = "1"
if user_choice == "1":
    secret_word = "break"
    trials = 0
    print("Hint:", end="")
    for letters in secret_word:
        print("-", end=" ")
    print()
    while True:
        guess = input("What is your guess: ")