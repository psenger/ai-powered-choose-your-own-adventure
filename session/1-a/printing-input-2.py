# Po's Aussie Restaurant - Printing & Getting Input!
# Now we learn to SHOW information and ASK questions!

# ============================================
# SECTION 1: BASIC PRINTING
# ============================================
# print() shows messages to the screen

print("="*40)
print(" Welcome to Po's Aussie Restaurant!")
print("          ")
print("="*40)

# Print multiple things with commas
restaurant = "Po's Place"
location = "Sydney"
print("Restaurant:", restaurant, "in", location)

# ============================================
# SECTION 2: FANCY PRINTING WITH F-STRINGS
# ============================================
# f-strings let us put variables INSIDE our text!
# Just put 'f' before the quote and use {variable_name}

chef = "Master Po"
specialty = "Vegemite Dumplings"
price = 12

print(f"G'day! I'm {chef}!")
print(f"My specialty is {specialty}")
print(f"Only ${price} - that's bonzer value, mate!")

# Math inside f-strings!
pizza_slices = 8
friends = 2
print(f"Each friend gets {pizza_slices / friends} slices!")

# Multiple variables in one line
food = "Kangaroo Pizza"
spicy_level = "Extra Hot"
print(f"Try our {food} - it's {spicy_level}! ")

# ============================================
# SECTION 3: GETTING INPUT FROM USERS
# ============================================
# input() asks questions and stores the answers!

print("\n === WELCOME TO PO'S ORDER SYSTEM === ")

customer_name = input("What's your name, mate? ")
print(f"G'day {customer_name}! Great to meet ya!")

favorite_food = input("Do you like pizza or noodle bowls? ")
print(f"Awesome choice! {favorite_food} coming right up!")

# ============================================
# SECTION 4: BUILDING AN ORDER
# ============================================
# Let's take a complete food order!

print("\n === LET'S BUILD YOUR ORDER === ")

# Get the main dish
dish = input("Choose your dish (pizza/noodle bowl/dumplings): ")
print(f"Excellent! One {dish} selected!")

# Get the topping
topping = input("What topping? (vegemite/kangaroo/tim-tam/fairy-bread): ")
print(f"Crikey! {topping} is a ripper choice!")

# Get size
size = input("What size? (small/medium/large): ")
print(f"One {size} {dish} with {topping}!")

# ============================================
# SECTION 5: FUN WITH INPUT - PO'S GREETING
# ============================================
# Create a personalized greeting system

print("\n === PO WANTS TO KNOW YOU! === ")

name = input("What's your name? ")
age = input("How old are you? ")
favorite_aussie_thing = input("Favorite Aussie thing? (kangaroo/koala/vegemite/beach): ")

print(f"\nSkadoosh, {name}!")
print(f"You're {age} years old and you love {favorite_aussie_thing}!")
print(f"Po thinks you're awesome!")

# ============================================
# SECTION 6: ORDER SUMMARY WITH F-STRINGS
# ============================================
# Combine everything for a fancy receipt!

print("\n === YOUR ORDER SUMMARY === ")

customer = input("Customer name: ")
order = input("What did you order: ")
topping_choice = input("Topping: ")
drink = input("Drink (Milo/Lemon Squash/Bundaberg): ")

# Create a fancy receipt
print("\n" + "=" * 40)
print(f"    PO'S AUSSIE RESTAURANT ")
print("=" * 40)
print(f"Customer: {customer}")
print(f"Order: {order} with {topping_choice}")
print(f"Drink: {drink}")
print("=" * 40)
print("Skadoosh! Enjoy your meal, mate!")
print("=" * 40)

# ============================================
# SECTION 7: CONVERTING INPUT TO NUMBERS!
# ============================================
# input() always gives us TEXT (strings)
# We need to convert to numbers for math!

print("\n === CALCULATING YOUR BILL === ")

# Get the price as a string first
pizza_price_text = input("How much is the pizza? $")
print(f"You typed: '{pizza_price_text}' - this is TEXT!")

# Convert to a number using int()
pizza_price_number = int(pizza_price_text)
print(f"Converted to number: {pizza_price_number}")

# Now we can do math!
quantity = input("How many pizzas? ")
quantity_number = int(quantity)

total = pizza_price_number * quantity_number
print(f"\n {quantity_number} pizzas at ${pizza_price_number} each = ${total}")

# ============================================
# SECTION 8: CALCULATING CHANGE
# ============================================
# A real cash register calculation!

print("\n === PO'S CASH REGISTER === ")

order_cost = input("Order total: $")
order_cost_number = int(order_cost)

payment = input("Customer payment: $")
payment_number = int(payment)

# Calculate change
change = payment_number - order_cost_number

print(f"\nOrder: ${order_cost_number}")
print(f"Paid: ${payment_number}")
print(f"Change: ${change}")

if change >= 0:
    print(" Payment complete! Here's your change, mate!")
else:
    print(" Not enough money! Need more dollarydoos!")

# ============================================
# SECTION 9: COMPLETE ORDER WITH PRICE CALCULATION
# ============================================

print("\n" + "="*50)
print(" COMPLETE ORDER WITH CALCULATIONS ")
print("="*50)

customer_name = input("\nCustomer name: ")

# Get base price
base_price = input("Base price: $")
base_price_num = int(base_price)

# Get topping price
topping_price = input("Topping price: $")
topping_price_num = int(topping_price)

# Get quantity
quantity = input("Quantity: ")
quantity_num = int(quantity)

# Calculate total
item_total = base_price_num + topping_price_num
order_total = item_total * quantity_num

# Get payment
customer_payment = input(f"Total is ${order_total}. Payment: $")
customer_payment_num = int(customer_payment)

# Calculate change
customer_change = customer_payment_num - order_total

# Print final receipt
print("\n" + "="*50)
print(" FINAL RECEIPT ")
print("="*50)
print(f"Customer: {customer_name}")
print(f"Base price: ${base_price_num}")
print(f"Topping: ${topping_price_num}")
print(f"Quantity: {quantity_num}")
print(f"Item total: ${item_total}")
print(f"Order total: ${order_total}")
print(f"Payment: ${customer_payment_num}")
print(f"Change: ${customer_change}")
print("="*50)
print(" Skadoosh! Thanks for coming to Po's!")
print("="*50)


