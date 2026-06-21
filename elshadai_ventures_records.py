#This program is used by  a beverage company(Elshadai Ventures Limited) to store its customers data

import csv

def add_customer(customer_list,name,phone_number,email,date_added):
    #This function adds customer information to the records
    #Parameters:
    #Customer_list:A list that contains all the customers information
    #Name: The customers name
    #email:The customers email addresss
    #date_added:The day the customers information was entered

    customer ={
        "name":name,
        "phone_number":phone_number,
        "email":email,
        "date_added":date_added
    }
    customer_list.append(customer)

def find_customer(customer_list,name):
        #This function helps access a cusstomers information by their name
        #Parameters:
        #Customer_list:This is a list that contains all the customers information
        #Name:The name of the customer that wants their record found

        for customer in customer_list:
            if customer["name"].lower() ==name.lower():
                return customer
        return None

def update_customer(customer_list,name,new_name,new_phone_number,new_email_address,new_date):
         #This function changes the information in a customrs record when called
         # Parameters:
         # customer_list:This is a  list that contains all the customers information
         # name:The new name of the customer you are searching for
         # new_name:The new name the customer wants to change to
         # new_phone_number:The new phone number of the customer
         # new_email_address:The new email of the customer
         # new_date:The new date the recent information was added

        for customer in customer_list:
            if customer["name"].lower() == name.lower():
                customer["name"] = new_name
                customer["phone"] = new_phone_number
                customer["email"] = new_email_address
                customer["date_added"] = new_date
                return True
        return False
def remove_customer(customer_list,name):
         #This function removes a customers information from the records
         #Parameters:
         #customer_list:This is a list that contains all the customeers information
         #name:The name of the customer that is to be removed

        for customer in customer_list:
            if customer["name"].lower() == name.lower():
                customer_list.remove(customer)
                return True
        return False
def display_customer(customer):
        #This function displays a customer record when called
        #Parameters:
        #Customer:This is a dictionary that contains one customers information

        print(f"Name: {customer["name"]}")
        print(f"Phone Number: {customer["phone_number"]}")
        print(f"Email: {customer["email"]}")
        print(f"Date: {customer["date_added"]}")
        print()

def display_all_customers(customer_list):
        #This function displays all stored customers record 
        #Parameters:
        #customer_list:This is a list that contains all the customers information

        for customer in customer_list:
            display_customer(customer)

def save_customer_data(customer_list,filename):
      #This function saves all customers record to a csv file
      #Parameters:
      #customer_list:A list that contains all the customers information
      #Filename:The name of the file where records will be stored

      with open(filename,"w",newline="") as file:
            writer = csv.writer(file)

            writer.writerow(
                  ["name","phone_number","email","date_added"]
            )

            for customer in customer_list:
                  writer.writerow([
                        customer["name"],
                        customer["phone_number"],
                        customer["email"],
                        customer["date_added"]
                  ])

def load_customer_data(filename):
      #This function loads customer records from a csv file 
      #Parameters:
      #Filename:The name of the file containing customer records.

      customer_list = []

      try:
            with open(filename,"r",newline="") as file:
                  reader = csv.DictReader(file)
                  for row in reader:
                        customer = {
                              "name": row["name"],
                              "phone_number": row["phone_number"],
                              "email": row["email"],
                              "date_added": row["date_added"]
                        }
                        customer_list.append(customer)
      except FileNotFoundError:
            pass
      
      return customer_list

def main():
      #This is the main function, and it is the control room for the whole program
      #It is where functions will be called too

      customer_list = load_customer_data("customers.csv")

      while True:
            print("Welcome to Elshadai ventures limited record store😊 ")
            print()
            print("What do you want to do today? ")
            
            print("1 Add customer")
            print("2 Search for customer")
            print("3 Update customer record")
            print("4 Remove customer record")
            print("5 Display all customer record")
            print("6 Exit")

            print()

            user_choice = input("Enter your choice(1-6): ")

            if user_choice == "1":
                  customer_name = input("Enter the customer name: ").lower()
                  phone_number = input("Enter the customer phone number: ")
                  email_address = input("Enter the customer email address: ").lower()
                  current_date = input("Enter todays date: ")

                  add_customer(
                        customer_list,
                        customer_name,
                        phone_number,
                        email_address,
                        current_date
                  )
                  print("Customers information succesfully added😊 ")

            elif user_choice == "2":
                  customer_name = input("Enter the customer name to search: ").lower()

                  found_customer = find_customer(
                        customer_list,
                        customer_name
                  )
                  if found_customer:
                        display_customer(found_customer)
                  else:
                        print("Customer not found! ")
            
            elif user_choice == "3":
                  name = input("Enter customer name to update: ").lower()

                  found_customer = find_customer(
                        customer_list,
                        name
                  )
                  
                  if found_customer:
                        print("Current customer information: ")
                        display_customer(found_customer)

                        new_name = input("Enter new name: ").lower()
                        new_phone_number = input("Enter new phone number: ")
                        new_email_address = input("Enter new email: ").lower()
                        new_date = input("Enter new date: ")

                        updated = update_customer(
                              customer_list,
                              name,
                              new_name,
                              new_phone_number,
                              new_email_address,
                              new_date
                        )

                        if updated:
                              print("Customer information updated successfully. ")
                        else:
                              print("Customer not found! ")
            elif user_choice == "4":

                  customer_name = input("Enter a name: ")

                  removed = remove_customer(
                        customer_list,
                        customer_name
                  )

                  if removed:
                        print("Customer information deleted successfully from record. ")
                  else:
                        print("Customer not found! ")
            elif user_choice == "5":
                  display_all_customers(customer_list)
            elif user_choice == "6":
                  save_customer_data(
                        customer_list,
                        "customers.csv"
                  )

                  print("Goodbye😘 ")

                  break

            else:
                  print("Invalid choice, please read through the options carefully 🤦‍♀️ ")

if __name__ == "__main__":
    main()