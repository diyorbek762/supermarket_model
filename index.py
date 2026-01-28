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

username = input("Please enter the username:  ")

password = input("Please enter password:  ")
current_user = None
for user in users:
    if user.username == username and user.password == password:
        print(f"Welcome {user.username}")
        current_user = user
        break

if current_user == None:
    print("User not found or Invalid password")
else:
    while True:
        if current_user.user_type == "admin":
            print("---Admin Menu---")
            print("1. Add product")
            print("2. Remove product")
            print("3. Show products")
            print("4. Exit")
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
                p_to_remove = input("Please enter product name to remove: ")
                found_product = False
                result_str_admin = ""
                for product in my_supermarket.products:
                    if p_to_remove == product.name:
                        result_str_admin = my_supermarket.remove_product(product)
                        found_product = True
                        break
                if found_product:
                    print(f"{result_str_admin}")
                else:
                    print(f"{p_to_remove} is not found in the storage!")
                        
                
            elif user_action == "Show products" or user_action == "3":
                my_supermarket.list_products()
            elif user_action == "Exit" or user_action == "4":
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
            print("6. Exit")
            user_action = input("Enter your option exactly as written or number: ")
            if user_action == "Show products" or user_action == "1":
                my_supermarket.list_products()
            elif user_action == "Add to basket" or user_action == "2":
                print("Adding to basket...")
                p_name_sale = input("Please enter product name: ")
                try:
                    p_quantity_sale = int(input("Please enter the quantity: "))
                except ValueError:
                    print("Please write in number digits")
                    continue
                found_product = False
                result_str = ""
                for product in my_supermarket.products:
                    if p_name_sale == product.name:
                        if product.amount >= p_quantity_sale:
                            print(current_user.add_to_basket(product, p_quantity_sale))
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
            elif user_action == "Exit" or user_action == "6":
                print("Goodbye")
                break
        
