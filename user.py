from supermarket import Supermarket

class User:
    def __init__(self, username, password, user_type):
        self.username = username
        self.password = password
        self.user_type = user_type

class Client(User):
    def __init__(self, username, password, user_type):
        super().__init__(username, password, user_type)
        self.balance = 0
        self.basket = {}
    def add_to_basket(self, product, amount):
        if product not in self.basket:
            self.basket[product] = amount
        else:
            self.basket[product] += amount
        return "Added to the basket"
    def view_basket(self):
        print("---Your basket---")
        total = 0
        for product, quantity in self.basket.items():
            print(f"{product.name}: {quantity} * {product.price} = {product.price * quantity:.2f} sum")
            total += product.price * quantity
        return f"Total: {total:.2f} sum"
    def deposit_to_balance(self, deposit_amount):
        if deposit_amount > 0:    
            self.balance += deposit_amount
            print(f"Balance updated to {self.balance} sum")
            return "You  can continue purchasing!"
        else:
            return "Invalid amount!"
    def checkout(self):
        total_price = 0
        for product, quantity in self.basket.items():
            total_price += product.price * quantity
        if self.balance >= total_price:
            return f"After purchasing, You will have {self.balance - total_price} sum left!"
        else:
            return "Not enough in balance"
    def complete_purchase(self, supermarket):
        total_price_2 = 0
        for product2, quantity2 in self.basket.items():
            total_price_2 += product2.price * quantity2
        if self.balance >= total_price_2:
            remaining_money = self.balance - total_price_2
            self.balance = remaining_money
            for product_sale, quantity_sale in self.basket.items():
                supermarket.sell_product(product_sale, quantity_sale)
            self.basket = {}
            return f"Purchased successfully, {self.balance} sum left in your balance!"
        else:
            return "Invalid balance"
    def view_balance(self):
        return self.balance

class Admin(User):
    def __init__(self, username, password, user_type):
        super().__init__(username, password, user_type)