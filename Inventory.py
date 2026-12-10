class Inventory:
    def __init__(self, item_id, item_name, stock_count, price):
        self.item_id = {}
        self.item_name = {}
        self.stock_count = {}
        self.price = {}
#add item to inventory
    def add_item(self, item_id, item_name, stock_count, price):
        self.item_id[item_id] = item_id
        self.item_name[item_id] = item_name
        self.stock_count[item_id] = stock_count
        self.price[item_id] = price
        