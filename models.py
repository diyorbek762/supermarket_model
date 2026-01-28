class Product:
    def __init__(self, name, price, amount, amount_type):
        self.name = name
        self.price = price
        self.amount = amount
        self.amount_type = amount_type
    def edit_product(self, attribute_name, new_value):
        if attribute_name == "name":
            self.name = new_value
        elif attribute_name == "price":
            self.price = new_value
        elif attribute_name == "amount":
            self.amount = new_value
            



