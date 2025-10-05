# Po's Aussie Restaurant - Learning Variables!
# Welcome to coding with Kung Fu Panda!

# ============================================
# SECTION 1: STRING VARIABLES (Text/Words)
# ============================================
# Strings are words or sentences in quotes

restaurant_name = "Po's Awesome Aussie Dumplings"
chef_name = "Master Po"
catchphrase = "Skadoosh, mate!"

# Aussie greetings are strings too!
greeting = "G'day! Welcome to"

print(f"{greeting} {restaurant_name}")
print(f"The chef is: {chef_name}")
print(f"{catchphrase}")

# ============================================
# SECTION 2: NUMBER VARIABLES (Integers)
# ============================================
# Numbers WITHOUT quotes - we can do math with these!

pizza_price = 12
noodle_bowl_price = 10
dumpling_price = 8

# Po counts his ingredients
kangaroo_meat_kg = 5
vegemite_jars = 3
tim_tams_boxes = 7

print(f" Pizza costs ${pizza_price}")
print(f" Noodle Bowl costs ${noodle_bowl_price}")
print(f" Dumplings cost ${dumpling_price}")

# We can do math with numbers!
total_food_price = pizza_price + noodle_bowl_price + dumpling_price
print(f"Total if you buy everything: ${total_food_price}")

# ============================================
# SECTION 3: MORE NUMBER FUN
# ============================================
# Different math operations

topping_price = 2
extra_toppings = 3

# Multiplication - if we add 3 toppings at $2 each
total_toppings_cost = topping_price * extra_toppings
print(f"3 toppings cost: ${total_toppings_cost}")

# Division - sharing pizza slices
pizza_slices = 8
friends = 4
slices_per_friend = pizza_slices / friends
print(f"Each friend gets {slices_per_friend} slices")

# ============================================
# SECTION 4: BOOLEAN VARIABLES (True/False)
# ============================================
# Booleans are either True or False (capital T and F!)

restaurant_open = True
is_spicy = False
has_vegemite = True
sold_out = False

print(f"Is the restaurant open? {restaurant_open}")
print(f"Is this dish spicy? {is_spicy}")
print(f"Do we have vegemite? {has_vegemite}")

# Drop bear warning system! 
drop_bear_nearby = False
safe_to_eat_outside = True

print(f" Drop bear alert: {drop_bear_nearby}")
print(f"Safe to eat outside: {safe_to_eat_outside}")

# ============================================
# SECTION 5: MIXING IT ALL TOGETHER!
# ============================================
# Po's complete restaurant stats

# Strings (text)
special_dish = "Vegemite Dumpling Surprise"
chef_mood = "Happy as a kangaroo!"

# Numbers
customers_today = 47
dumplings_sold = 156
money_earned = 890

# Booleans
kitchen_clean = True
out_of_fairy_bread = False

# Let's see Po's day summary!
print("\n === PO'S DAILY REPORT === ")
print(f"Special dish today: {special_dish}")
print(f"Chef Po is: {chef_mood}")
print(f"Customers served: {customers_today}")
print(f"Dumplings sold: {dumplings_sold}")
print(f"Money earned: ${money_earned}")
print(f"Kitchen clean? {kitchen_clean}")
print(f"Out of fairy bread? {out_of_fairy_bread}")
