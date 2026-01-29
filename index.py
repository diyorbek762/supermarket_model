from models import Product
from user import User, Client, Admin
from supermarket import Supermarket

my_supermarket = Supermarket("Diyorbek's marketplace", "Uzb, Chortoq")

product1 = Product("Apple", 5000, 50, "kg")
product2 = Product("Bread", 3000, 20, "loaf")
product3 = Product("Milk", 12000, 10, "bottle")

my_supermarket.add_product(product1)
my_supermarket.add_product(product2)
my_supermarket.add_product(product3)

admin1 = Admin("Diyorbek", "1234", "admin")
client1 = Client("John", "4321", "client")

users = [admin1, client1]
current_user = None
attempts = 3
found = False
while attempts > 0 and found == False:
    username = input("Please enter the username:  ")

    password = input("Please enter password:  ")
    for user in users:
        if user.username == username and user.password == password:
            print(f"Welcome {user.username}")
            current_user = user
            found = True
            break
    if found == False:
        attempts -= 1
        if attempts>=1:
            print("Failed to match the username or password: Try again!")
        else:
            print("Access denied!")
    else:
        break

    

if current_user != None:
    while True:
        if current_user.user_type == "admin":
            print("---Admin Menu---")
            print("1. Add product")
            print("2. Remove product")
            print("3. Show products")
            print("4. Edit product")
            print("5. Exit")
            user_action = input("Enter your option exactly as written or number: ")
            if user_action == "Add product" or user_action == "1":
                p_name = input("Product name: ")
                try:
                    p_price = int(input("Enter the price: "))
                    p_quantity = int(input("Enter the amount: "))
                except ValueError:
                    print("Please write in number digits")
                    continue
                p_type = input("Type (kg, loaf, etc): ")

                new_product = Product(p_name, p_price, p_quantity, p_type)

                my_supermarket.add_product(new_product)
                print(f"{p_name} added successfully to the storage!")

            elif user_action == "Remove product" or user_action == "2":
                print(my_supermarket.list_products())
                try:
                    p_number = int(input("Please enter product number to remove: "))
                except ValueError:
                    print("Invalid input!")
                    p_number = None
                if p_number != None:
                    print(my_supermarket.remove_product(p_number))
            elif user_action == "Show products" or user_action == "3":
                my_supermarket.list_products()
            elif user_action == "Edit product" or user_action == "4":
                to_edit = input("Please enter what to edit: ")
                for product in my_supermarket.products:
                    if product.name == to_edit:
                        choice_of_change = input("What would you like to change? (name/price/amount): ")
                        if choice_of_change == "name":
                            new_name = input("Provide the new name: ")
                            product.edit_product(choice_of_change, new_name)
                        elif choice_of_change == "price":
                            try: 
                                new_price = float(input("Enter the new price: "))
                                product.edit_product(choice_of_change, new_price)
                            except ValueError:
                                print("Invalid price!")
                        elif choice_of_change == "amount":
                            try:
                                new_amount = float(input("Enter the new amount: "))
                                product.edit_product(choice_of_change, new_amount)
                            except ValueError:
                                print("Invalid amount!")
                        else:
                            print("Incorrect details, avoid typos!")
                    
            elif user_action == "Exit" or user_action == "5":
                print("Goodbye")
                break
            else:
                print("Invalid action")

        elif current_user.user_type == "client":
            print("---Client Menu---")
            print("1. Show products")
            print("2. Add to basket")
            print("3. View basket")
            print("4. Purchase")
            print("5. Deposit balance")
            print("6. Edit basket")
            print("7. View my balance")
            print("8. Exit")
            user_action = input("Enter your option exactly as written or number: ")
            if user_action == "Show products" or user_action == "1":
                my_supermarket.list_products()
            elif user_action == "Add to basket" or user_action == "2":
                my_supermarket.list_products()
                print("Adding to basket...")
                p_name_sale = input("Please enter product name: ")
                try:
                    p_name_sale = int(p_name_sale)
                except ValueError:
                    p_name_sale = p_name_sale
                else:
                    if p_name_sale <= 0:
                        print("Invalid number!")

                try:
                    p_quantity_sale = int(input("Please enter the quantity: "))
                except ValueError:
                    print("Please write in number digits")
                    continue
                found_product = False
                result_str = ""
                for i, product in enumerate(my_supermarket.products):
                    if p_name_sale == product.name or p_name_sale == i+1:
                        if product.amount >= p_quantity_sale:
                            print(current_user.add_to_basket(product, p_quantity_sale))
                            product.amount -= p_quantity_sale
                        else:
                            print(f"Only {product.amount} left")
                        found_product = True
                        break
                if not found_product:
                    print(f"Product not found")
            elif user_action == "View basket" or user_action == "3":
                print(current_user.view_basket())
            elif user_action == "Purchase" or user_action == "4":
                print("Purchasing...")
                checkout_msg = current_user.checkout()
                print(checkout_msg)
                if checkout_msg != "Not enough in balance":
                    answer_yes_no = input("Will you proceed the purchase?(only Yes/No) ")
                    if answer_yes_no.lower() == "yes":
                        print(current_user.complete_purchase(my_supermarket))
                    else:
                        print("Going back to the menu...")
            elif user_action == "Deposit balance" or user_action == "5":
                try:
                    deposit_amount = float(input("Enter deposit amount: "))
                except ValueError:
                    print("Please write in number digits")
                    continue
                print(current_user.deposit_to_balance(deposit_amount))
            elif user_action == "Edit basket" or user_action == "6":
                # current_basket = {name_in_basket : amount for name_in_basket, amount in current_user.basket.items()}
                # print(current_basket)
                counter = 1
                for name_in_basket, amount in current_user.basket.items():
                    print(f"{counter}) {name_in_basket.name} : {amount} {name_in_basket.amount_type}")
                    counter += 1
                to_edit_basket = input("What do you want to change(product/amount): ")
                if to_edit_basket.lower() == "product":
                    product_to_remove = input("Please enter the product name to remove: ")
                    # if product_to_remove in current_user.basket:
                    found = False
                    found_product = None
                    for product in current_user.basket.keys():
                        if product.name == product_to_remove:
                            found_product = product
                            found = True
                    if found:
                        del current_user.basket[found_product]
                        print("Product removed successfully from your basket!")
                    elif not found:
                        print("Invalid product name!")
                elif to_edit_basket.lower() == "amount":
                    try:
                        name_amount_to_edit = input("Please enter product name to change amount: ")
                        amount_to_edit = float(input("Please enter the new amount: "))

                        if amount_to_edit < 0:
                            print("Quantity cannot be negative! Enter 0 to remove or a positive number to update.")
                            continue 
        
                    except ValueError:
                        print("Invalid amount!")
                    else:
                        for product_in_basket in current_user.basket.keys():
                            if name_amount_to_edit == product_in_basket.name:
                                current_amount = current_user.basket.get(product_in_basket)
                                difference = current_amount - amount_to_edit
                                found = False
                                for product in my_supermarket.products:
                                    if product.name == name_amount_to_edit:
                                        found = True
                                        if difference > 0:
                                            product.amount += difference
                                            if amount_to_edit == 0:
                                                del current_user.basket[product_in_basket]
                                                print(f"{name_amount_to_edit} removed from basket.")
                                            else:
                                                current_user.basket[product_in_basket] = amount_to_edit
                                                print("Edited successfully")
                                            break
                                        elif difference < 0 and product.amount >= abs(difference):
                                            product.amount -= abs(difference)
                                            current_user.basket[product_in_basket] = amount_to_edit
                                            print("Edited successfully")
                                            break
                                        elif difference < 0 and product.amount <= abs(difference):
                                            print(f"Only {product.amount} left in the stock!")
                                            break
                                        else:
                                            print("No need to change!")
                                            break
                                if not found:
                                    print(f"Sorry, {name_amount_to_edit} is not available in our supermarket.")
                                break
                        else:
                            print("Invalid product name!")
            elif user_action == "View my balance" or user_action == "7":
                print(f"{current_user.view_balance()} sum")

            elif user_action == "Exit" or user_action == "8":
                print("Goodbye")
                break
        
