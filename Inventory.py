 # Initialize an empty inventory dictonary
class Inventory:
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
   # Update an existing item
def update_item(self, item_id, item_name=None, stock_count=None, price=None):
        if item_id in self.items:

            if item_name is not None:
                self.items[item_id]["item_name"] = item_name

            if stock_count is not None:
                self.items[item_id]["stock_count"] = stock_count

            if price is not None:
                self.items[item_id]["price"] = price

            print(f"Item {item_id} updated successfully.")

        else:
            print(f"Item ID {item_id} not found.")

    # Check the details of an item
def check_item_details(self, item_id):
        if item_id in self.items:
            print("\n--- ITEM DETAILS ---")
            print(f"Item ID: {item_id}")
            print(f"Item Name: {self.items[item_id]['item_name']}")
            print(f"Stock Count: {self.items[item_id]['stock_count']}")
            print(f"Price: Ksh {self.items[item_id]['price']}")
        else:
            print(f"Item ID {item_id} not found.")


# Create an inventory object
my_inventory = Inventory()

# 1. Add items
my_inventory.add_item(101, "Laptop", 10, 50000)
my_inventory.add_item(102, "Mouse", 25, 800)
my_inventory.add_item(103, "Keyboard", 15, 1500)

# 2. Update an item
my_inventory.update_item(101, stock_count=8, price=48000)

# 3. Check item details
my_inventory.check_item_details(101)
my_inventory.check_item_details(102)

# Print the complete inventory
print("\n--- COMPLETE INVENTORY ---")
print(my_inventory.items)
