# Po's Aussie Restaurant - FINAL PROJECT!
# The Ultimate Soup Shop Challenge!
# Combining EVERYTHING we learned!

print("="*50)
print("   WELCOME TO PO'S SOUP SHOP!")
print("="*50)

# ============================================
# THE MENU - Array of toppings!
# ============================================

toppings_menu = [
    "vegemite",
    "kangaroo",
    "noodles",
    "chicken",
    "veggies"
]

# Prices
soup_base_price = 10
topping_price = 3

# ============================================
# SHOW THE MENU
# ============================================

print("\nAvailable Toppings:")
for topping in toppings_menu:
    print(f"  - {topping}: ${topping_price}")

print(f"\nSoup base price: ${soup_base_price}")

# ============================================
# GET ORDER
# ============================================

print("\n" + "-"*50)

# Get topping choice
topping_choice = input("What topping do you want in your soup? ")

# Check if topping is on menu
if topping_choice not in toppings_menu:
    print(f"Sorry, '{topping_choice}' is not on the menu!")
    print("NO SOUP FOR YOU!")
else:
    # Get number of soups
    num_soups_text = input("How many soups? ")

    try:
        num_soups = int(num_soups_text)  # Try to convert to number

        # Calculate total cost
        cost_per_soup = soup_base_price + topping_price
        total_cost = cost_per_soup * num_soups

        print(f"\nYour Order:")
        print(f"   {num_soups} soup(s) with {topping_choice}")
        print(f"   ${cost_per_soup} per soup x {num_soups} = ${total_cost}")

        # Get payment
        payment_text = input(f"\nTotal: ${total_cost}. How much money do you have? $")

        try:
            payment = int(payment_text)  # Try to convert to number

            # Check if enough money
            if payment >= total_cost:
                change = payment - total_cost
                print(f"\nPayment successful!")
                print(f"Change: ${change}")
                print("\nHere's your soup(s)! Skadoosh!")
                print("="*50)
            else:
                # Not enough money!
                shortage = total_cost - payment
                print(f"\nMORE MONEY!")
                print(f"You need ${shortage} more!")
                print("\nNO SOUP FOR YOU!")
                print("="*50)

        except:
            # Payment conversion failed
            print("\nThat's not a valid number!")
            print("NO SOUP FOR YOU!")
            print("="*50)

    except:
        print("NO SOUP FOR YOU!")
        print("="*50)
