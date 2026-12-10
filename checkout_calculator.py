# variable and data types
store_name ="KIPEARTH"
tax_rate =0.08
free_bag_limit = 3
is_store_open:True

#user input and type conversion

user_name = str(input("What is your name ?"))
item_price = float(input("what is the item price ?"))
quantity = int(input("number of item"))
member_status = str(input ("Are you a loyalty member?(yes/no)"))

#arithmetic operators
subtotal = item_price * quantity
tax_amount = subtotal * tax_rate
total_cost = subtotal + tax_amount
#free bag)
get_free_bag = quantity >= free_bag_limit
is_member = member_status.lower() == "yes"# membership status check
# get discount if the user is a member
get_discount = is_member and subtotal >=20
#final total after discount
final_total = total_cost -( 5.0 * get_discount )


#recipt
print("-----" + store_name + "-----")
print("Customer Name:", user_name)
print("Subtotal:", subtotal)
print("Tax Amount:", tax_amount)
print("Final Total:", final_total)
print( " free REUSABLE BAG:", "Yes" if get_free_bag else "No")
print("Membership Discount Applied:", get_discount )
#store status
starting_stock = 50
reaining_stock = starting_stock - quantity
need_to_restock = reaining_stock < 10
ready_for_next_customer = reaining_stock > 0 and is_store_open
print("Remaining Stock:", reaining_stock)
print("Need to Restock:", need_to_restock)
print("Ready for Next Customer:", ready_for_next_customer)
