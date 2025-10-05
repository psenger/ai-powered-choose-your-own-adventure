# Po's Aussie Restaurant - Making Decisions!
# Learn IF, ELIF, ELSE - how programs make choices!

# ============================================
# SECTION 1: BASIC IF STATEMENTS
# ============================================
# IF lets us do something ONLY when something is true

restaurant_open = True

if restaurant_open:
    print("G'day! Come on in, mate!")

has_vegemite = True

if has_vegemite:
    print("We've got vegemite!\n")

# ============================================
# SECTION 2: IF and ELSE
# ============================================
# ELSE runs when the IF is false

age = 10

if age >= 12:
    print("You can have the spicy dumplings!")
else:
    print("Better stick to mild dumplings, mate!")

# Check money
money = 15
pizza_price = 12

if money >= pizza_price:
    print("You can buy the pizza! Bonzer!\n")
else:
    print("Not enough money for pizza, mate\n")

# ============================================
# SECTION 3: IF, ELIF, ELSE (Multiple Choices)
# ============================================
# ELIF = "else if" - check multiple conditions!

size = "medium"

if size == "small":
    print("Small pizza: $10")
elif size == "medium":
    print("Medium pizza: $15")
elif size == "large":
    print("Large pizza: $20")
else:
    print("Sorry, we don't have that size!\n")

# ============================================
# SECTION 4: COMPLETE ORDER EXAMPLE
# ============================================

dish = "pizza"
size = "large"
money = 25

print("=== ORDER CHECK ===")

# Check if dish exists
if dish == "pizza":
    print(f"{dish} is available!")

    # Check size and set price
    if size == "small":
        price = 10
    elif size == "medium":
        price = 15
    elif size == "large":
        price = 20

    print(f"Total price: ${price}")

    # Check if they can afford it
    if money >= price:
        print("Payment successful!")
        print("Skadoosh! Your order is cooking!")
    else:
        print("Not enough money!")
else:
    print("We don't serve that dish!")
