
class ShoppingCart:
    def __init__(self):
        self.items = []
        self.total_price = 0.0
        
    def add_item(self, item_name, price):
        self.items.append(item_name)
        self.total_price += price
    
    def remove_item(self, item_name, price):
        if item_name in self.items:
            self.items.remove(item_name)
            self.total_price -= price
        else:
            print(f"Item '{item_name}' not found in the cart.")

cart1 = ShoppingCart()
cart1.add_item("Laptop", 999.99)
cart1.add_item("Headphones", 199.99)
print("Items in cart:", cart1.items)
print("Total price:", cart1.total_price)    

