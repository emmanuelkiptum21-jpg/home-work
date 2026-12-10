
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


class Restaurant:
    # Initialize the restaurant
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


# Create a restaurant object
my_restaurant = Restaurant()

# 1. Add items to the menu
my_restaurant.add_item_to_menu("Ugali", 100)
my_restaurant.add_item_to_menu("Chicken", 350)
my_restaurant.add_item_to_menu("Chips", 150)
my_restaurant.add_item_to_menu("Chapati", 50)
my_restaurant.add_item_to_menu("Tea", 30)

# 2. Make table reservations
my_restaurant.book_tables(1, "John")
my_restaurant.book_tables(2, "Mary")
my_restaurant.book_tables(3, "Peter")

# 3. Take customer orders
my_restaurant.customer_order(1, ["Ugali", "Chicken"])
my_restaurant.customer_order(2, ["Tea", "Chapati"])
my_restaurant.customer_order(3, ["Chips", "Chicken"])

# 4. Print the menu
my_restaurant.print_menu()

# 5. Print table reservations
my_restaurant.print_table_reservations()

# 6. Print customer orders
my_restaurant.print_customer_orders()
