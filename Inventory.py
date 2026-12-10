 # Initialize an empty inventory dictonary
def __init__(self):
        self.inventory = {}

    # Add a new item to the inventory
def add_item(self, item_id, item_name, stock_count, price):
        if item_id in self.items:
            print(f"Item ID {item_id} already exists.")
        else:
            self.items[item_id] = {
                "item_name": item_name,
                "stock_count": stock_count,
                "price": price
            }
            print(f"{item_name} added successfully.")