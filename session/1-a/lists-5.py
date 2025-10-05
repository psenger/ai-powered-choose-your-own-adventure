# Po's Aussie Restaurant - Lists & Dictionaries!
# Master lists and learn about dictionaries!

# ============================================
# SECTION 1: BASIC LISTS
# ============================================
# Lists store multiple items

toppings = ["vegemite", "kangaroo", "tim-tam"]
print(f"Toppings: {toppings}")

# Access items by position (index starts at 0!)
print(f"First topping: {toppings[0]}")
print(f"Last topping: {toppings[-1]}")

# Add items
toppings.append("chicken")
print(f"After adding: {toppings}")

# Remove items
toppings.remove("tim-tam")
print(f"After removing: {toppings}\n")

# ============================================
# SECTION 2: LOOPING THROUGH LISTS
# ============================================

print("Menu:")
for topping in toppings:
    print(f"  - {topping}")

print()

# ============================================
# SECTION 3: LISTS WITH NUMBERS
# ============================================

prices = [10, 15, 20]

# Calculate total
total = 0
for price in prices:
    total = total + price

print(f"Total: ${total}\n")

# ============================================
# SECTION 4: INTRODUCING DICTIONARIES!
# ============================================
# Dictionaries store data with LABELS (keys)
# Format: {key: value}

pizza = {
    "name": "Aussie Special",
    "size": "Large",
    "price": 20
}

print(f"Pizza: {pizza}")

# Access values by key
print(f"Name: {pizza['name']}")
print(f"Size: {pizza['size']}")
print(f"Price: ${pizza['price']}")

print()

# ============================================
# SECTION 5: WORKING WITH DICTIONARIES
# ============================================

customer = {
    "name": "Bruce",
    "age": 10,
    "money": 25
}

print(f"Customer: {customer['name']}")
print(f"Age: {customer['age']}")
print(f"Money: ${customer['money']}")

# Change a value
customer["money"] = customer["money"] - 10
print(f"Money after purchase: ${customer['money']}")

print()

# ============================================
# SECTION 6: LIST OF DICTIONARIES
# ============================================
# Store multiple orders!

orders = [
    {"customer": "Sheila", "item": "Pizza", "price": 15},
    {"customer": "Bruce", "item": "Noodles", "price": 12},
    {"customer": "Kylie", "item": "Dumplings", "price": 8}
]

print("All Orders:")
for order in orders:
    print(f"{order['customer']}: {order['item']} - ${order['price']}")

# Calculate total sales
total_sales = 0
for order in orders:
    total_sales = total_sales + order['price']

print(f"\nTotal Sales: ${total_sales}")
