# This program is for a shopping cart that allows user add items, remove items and see what is in their cart. 
# I added a welcome message, the $ currency symbol for prices, congratulatory messages after successful actions, and a goodbye message to improve the user experience.
print("Welcome to BeeMart! ")
cart = []
price_of_items = []
while True:
    print("1 Add items ")
    print("2 View cart ")
    print("3 Remove item ")
    print("4 Compute total ")
    print("5 Quit ")
    print()
    user_choice = input("Please enter an action(1-5) ")

    if user_choice == "1":
        shopping_list = input("What do you want to add: ")
        cart.append(shopping_list)
        price = float(input("What is the price of the item: "))
        price_of_items.append(price)
        print(f"{shopping_list} has been added successfully😊 ")

    elif user_choice == "2":
        number_of_items = len(cart)
        print("The contents of your shopping cart are: ")
        for index in range(number_of_items):
            print(f"{index + 1}. {cart[index]}-${price_of_items[index]:.2f}")

    elif user_choice == "3":
        number_of_items = len(cart)
        print("The contents of your shopping cart are: ")
        for index in range(number_of_items):
            print(f"{index + 1}. {cart[index]}-${price_of_items[index]:.2f} ")
        user_choice = int(input("What do you want to remove: "))
        discarded_item = user_choice - 1
        if 0 <= discarded_item < len(cart):
            cart.pop(discarded_item)
            price_of_items.pop(discarded_item)
            print("Item successfully removed😊")
        else:
            print("Sorry, that is not a valid number! ")
       

    elif user_choice == "4":
        total = sum(price_of_items)
        print(f"Your total shopping cost is: ${total:.2f}")
    elif user_choice == "5":
        print("Thank you, Goodbye😊 ")
        break
    else:
        print("Invalid user input! ")