# Po's Aussie Restaurant - Functions!
# Learn to create reusable code!

# ============================================
# SECTION 1: BASIC FUNCTIONS
# ============================================
# Functions are reusable blocks of code!
# def = define a function

def greet_customer():
    print("G'day mate! Welcome to Po's!")

# Call (use) the function
greet_customer()
greet_customer()  # Call it again!

print()

# ============================================
# SECTION 2: FUNCTIONS WITH PARAMETERS
# ============================================
# Parameters let us pass information to functions

def greet_by_name(name):
    print(f"G'day {name}!")

greet_by_name("Bruce")
greet_by_name("Sheila")

print()

# ============================================
# SECTION 3: FUNCTIONS THAT RETURN VALUES
# ============================================
# return sends a value back to use!

def calculate_pizza_price(size):
    if size == "small":
        return 10
    elif size == "medium":
        return 15
    elif size == "large":
        return 20

# Use the returned value
small_price = calculate_pizza_price("small")
print(f"Small pizza costs: ${small_price}")

large_price = calculate_pizza_price("large")
print(f"Large pizza costs: ${large_price}")

print()

# ============================================
# SECTION 4: FUNCTION WITH MATH
# ============================================

def calculate_total(base_price, topping_price, quantity):
    item_price = base_price + topping_price
    total = item_price * quantity
    return total

# Order 3 pizzas with toppings
result = calculate_total(15, 5, 3)
print(f"3 pizzas with toppings: ${result}")

print()

# ============================================
# SECTION 5: COMPLETE ORDER FUNCTION
# ============================================

def get_order_total(dish, size):
    """Calculate order total"""
    # Set base price by size
    if size == "small":
        price = 10
    elif size == "medium":
        price = 15
    elif size == "large":
        price = 20
    else:
        price = 0

    return price

# Use the function
pizza_total = get_order_total("pizza", "large")
print(f"Order total: ${pizza_total}")

noodle_total = get_order_total("noodles", "small")
print(f"Order total: ${noodle_total}")

print()
