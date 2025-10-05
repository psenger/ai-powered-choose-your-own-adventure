#  Po's Aussie Restaurant - Loops & Arrays! 
# Learn to repeat tasks and store multiple items!

# ============================================
# SECTION 1: FOR LOOPS - COUNTING
# ============================================
# Loops let us repeat code multiple times!

print(" Po is making dumplings!")
for dumpling in range(1, 6):  # Count from 1 to 5
    print(f"Dumpling #{dumpling} is ready!")
print("Skadoosh! All dumplings done!\n")

# Count backwards - closing time!
print(" Restaurant closing countdown:")
for minutes in range(5, 0, -1):  # 5, 4, 3, 2, 1
    print(f"{minutes} minutes until closing!")
print("Closed! See ya tomorrow, mate!\n")

# ============================================
# SECTION 2: INTRODUCING LISTS (ARRAYS!)
# ============================================
# Lists store multiple items in one variable!
# Lists use square brackets [ ]

toppings = ["vegemite", "kangaroo", "tim-tam", "fairy-bread"]
print(f" Available toppings: {toppings}")

# Access items by position (index starts at 0!)
print(f"First topping: {toppings[0]}")  # vegemite
print(f"Last topping: {toppings[-1]}")  # fairy-bread

# ============================================
# SECTION 3: LOOPING THROUGH LISTS
# ============================================
# This is SUPER powerful - loop through each item!

print("\n === PO'S TOPPING MENU === ")
for topping in toppings:
    print(f"- {topping}")

# ============================================
# SECTION 4: WHILE LOOPS
# ============================================
# WHILE loops repeat as long as something is true

print("\n Cooking dumplings:")
dumplings_to_make = 3

while dumplings_to_make > 0:
    print(f"Making dumpling... {dumplings_to_make} left!")
    dumplings_to_make = dumplings_to_make - 1
print("All dumplings cooked!\n")

# ============================================
# SECTION 5: CALCULATE TOTAL WITH LOOP
# ============================================

prices = [12, 10, 8]
total = 0

for price in prices:
    total = total + price

print(f" Total: ${total}\n")
