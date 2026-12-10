
class Restaurant:
    # Initialize the restaurant
    #dictionaries
    def __init__(self):
        self.menu_items = {}
        self.book_table = {}
        self.customer_orders = {}

    # Add food items to the menu
    def add_item_to_menu(self, item, price):
        self.menu_items[item] = price

    # Reserve a table
    def book_tables(self, table_number, customer_name):
        if table_number in self.book_table:
            print(f"Table {table_number} is already booked.")
        else:
            self.book_table[table_number] = customer_name
            print(f"Table {table_number} booked for {customer_name}.")

    # Take a customer's order
    def customer_order(self, table_number, items):
        if table_number not in self.book_table:
            print(f"Table {table_number} has not been reserved.")
            return

        for item in items:
            if item not in self.menu_items:
                print(f"{item} is not available on the menu.")
                return

        self.customer_orders[table_number] = items
        print(f"Order received for Table {table_number}.")

    # Print the menu
    def print_menu(self):
        print("\n--- RESTAURANT MENU ---")
        for item, price in self.menu_items.items():
            print(f"{item}: Ksh {price}")

    # Print table reservations
    def print_table_reservations(self):
        print("\n--- TABLE RESERVATIONS ---")
        for table, customer in self.book_table.items():
            print(f"Table {table}: {customer}")

    # Print customer orders
    def print_customer_orders(self):
        print("\n--- CUSTOMER ORDERS ---")
        for table, items in self.customer_orders.items():
            print(f"Table {table}:")
            for item in items:
                print(f"  {item} - Ksh {self.menu_items[item]}")

