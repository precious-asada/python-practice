# i created three levels for the user to choose from and also game rules and hint that anchor the game.
print("Welcome to brain wreck😈 ")
print()
print("Game rules: This game is a word puzzle game with three levels to keep you curious. When you start playing the game, hints will be displayed to you occassionally, depending on what you input. At the initial stage of the game, lines will be displayed which signifies the number of letters contained in the word,while playing the game you will notice some things, an underscore is telling you that the letter is not in that word, a lowercase letter that the letter is in the word but not in the right position and a uppercase letter that the letter is in the word and in the right position. Have fun thinking😊" )
print()
print("1 Easy Level ")
print("2 Medium level ")
print("3 Hard level ")
print("4 Exit Brain Wreck😈 ")
print()
user_choice = input("Enter a choice(1-4): ")
if user_choice == "1":
    print("Welcome to easy level! ")
    secret_word = "break"
    trials = 0
    print("Hint: ", end=" ")
    for letters in secret_word:
        print("-", end=" ")
    print() 
    number_of_letters = len(secret_word)
    while True:
        guess = input("What is your guess: ").lower()
        trials = trials + 1
        if len(guess) == len(secret_word):
            for index in range(number_of_letters):
                if guess[index] == secret_word[index]:
                    print(f"{secret_word[index].upper()}", end=" ")
                elif guess[index] in secret_word:
                    print(f"{guess[index].lower()}",end=" ")
                else:
                    print("_", end=" ")
            print()
            if guess == secret_word:
                print(f"The secret word is {secret_word}, you guessed it in {trials} guesses, congratulations! ")
                break
        else:
            print(f"The number of letters must be {number_of_letters}")             
if user_choice  == "2":
    print("Welcome to medium level! ")
    secret_word = "hyperbole"
    trials = 0
    print("Hint: ", end=" ")
    for letters in secret_word:
        print("-", end=" ")
    print()
    number_of_letters = len(secret_word)
    while True:
        guess = input("What is your guess: ").lower()
        trials = trials + 1
        if len(guess) == len(secret_word):
            for index in range(number_of_letters):
                if guess[index] == secret_word[index]:
                    print(f"{secret_word[index].upper()}", end=" ")
                elif guess[index] in secret_word:
                    print(f"{guess[index].lower()}", end=" ")
                else:
                    print("_",end=" ")
            print()
            if guess == secret_word:
                print(f"The secret_word is {secret_word}, you guessed it in {trials} guesses, congratulations! ")
                break
        else:
            print(f"The number of leters must be {number_of_letters}, try again! ")
if user_choice == "3":
    print("Welcome to hard level! ")
    secret_word = "pertinicious"
    trials = 0
    print("Hint: ", end=" ")
    for letters in secret_word:
        print("-", end=" ")
    print()
    number_of_letters = len(secret_word)
    while True:
        guess = input("What is your guess: ")
        trials = trials + 1
        if len(guess) == len(secret_word):
            for index in range(number_of_letters):
                if guess[index] == secret_word[index]:
                    print(f"{secret_word[index].upper()}", end=" ")
                elif guess[index] in secret_word:
                    print(f"{guess[index].lower()}", end=" ")
                else:
                    print("_", end=" ")
            print()
            if guess == secret_word:
                print(f"The secret word is {secret_word}, you guessed it in {trials} guesses,  congratulations! ")
                break
        else:
            print(f"The number of letters must be {number_of_letters}, try again! ")
if user_choice == "4":
    print("You are welcome for choosing brain wreck😈, hope to see you soon😊")