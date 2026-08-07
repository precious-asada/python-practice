cart = []
while True:
    print("Welcome to BeeMart! ")
    print()
    print("Choose an action below👇 ")
    print()
    print("1 Add items to cart ")
    print("2 View items in cart ")
    print("3 Remove item from cart ")
    print("4 Compute total ")
    print("5 Quit ")
    print()

    user_choice = input("Please enter an action(1-5) ")

    if user_choice == "1":
        shopping_list = input("What do you want to add: ")
        print(f"{shopping_list} has been successfully added ")
        cart.append(shopping_list)
    elif user_choice == "2":
        for items in cart:
            print(f"The contents of your cart are{items} ")
    elif user_choice == "5":
        print("Thank you, Goodbye! ")
        break
    else:
        print("Invalid user input! ")