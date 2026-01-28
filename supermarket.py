class Supermarket:
    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.products = []
        self.sales_history = []
        self.balance = 0
    def add_product(self, product):
        self.products.append(product)
        return "Product added!"
    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)
            return "Product removed"
        else:
            return "Not found in the product list!"
    def list_products(self):
        for product in self.products:
            print(f"{product.name}: {product.price}")

    def sell_product(self, product, quantity):
        if product.amount > 0 and product.amount >= quantity:
            product.amount -= quantity
            self.balance += product.price * quantity
            self.sales_history.append(f"{product.name}: {product.price * quantity} -- {quantity}")
            return "Product successfully sold!"
        elif product.amount > 0 and not product.amount >= quantity:
            return f"Only {product.amount} left"
        else:
            return "Stock is empty"



