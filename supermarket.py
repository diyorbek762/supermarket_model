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
    def remove_product(self, index):
        if index <= len(self.products) and not index <= 0:
            self.products.remove(self.products[index-1])
            return "Product removed"
        else:
            return "Invalid number!"
    def list_products(self):
        for index, product in enumerate(self.products, start=1):
            print(f"{index}) {product.name}: {product.price} sum | {product.amount} {product.amount_type}")
        return f"Total products: {len(self.products)}"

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



