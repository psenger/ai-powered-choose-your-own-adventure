#  Po's Aussie Restaurant - Error Handling! 
# Learn to handle mistakes and errors like a KUNG FU MASTER!
# The legendary "NO MONEY NO FOOD!" rule applies here!

# ============================================
# SECTION 1: WHY WE NEED ERROR HANDLING
# ============================================
# Sometimes users make mistakes - we need to handle them!

# This would CRASH without error handling:
# age = int("hello")  # Can't convert "hello" to a number!

# But we can catch errors with TRY and EXCEPT!
print(" === ERROR HANDLING BASICS === \n")

# ============================================
# SECTION 2: BASIC TRY-EXCEPT
# ============================================
# TRY to do something, EXCEPT if there's an error

try:
    age = int("hello")  # This will cause an error!
    print("This won't print")
except:
    print(" Oops! That didn't work, mate!")

print("But the program keeps running! \n")

# ============================================
# SECTION 3: HANDLING NUMBER INPUT ERRORS
# ============================================
# Kids often type letters instead of numbers!

print("=== SAFE NUMBER INPUT ===")

try:
    user_age = input("How old are you? ")
    age_number = int(user_age)
    print(f"You're {age_number} years old! Bonzer!")
except:
    print(" That's not a number, mate! Try again with just digits!")

print()

# ============================================
# SECTION 4: THE LEGENDARY "NO MONEY NO FOOD!"
# ============================================
# Po's restaurant rule - you need money to eat!

print(" === NO MONEY NO DUMPLING! === ")

pizza_price = 15

try:
    customer_money = input("How much money do you have? $")
    money_amount = int(customer_money)  # Try to convert to number

    if money_amount >= pizza_price:
        print(f" Great! You have ${money_amount}")
        print(f" Here's your pizza! Enjoy!")
        change = money_amount - pizza_price
        print(f" Your change: ${change}")
    else:
        print(f" NO MONEY NO FOOD!")
        print(f"   You have ${money_amount} but need ${pizza_price}")
        print(f"   Come back when you have more dollarydoos!")

except:
    print(" That's not valid money! Enter a number please!")
    print(" NO MONEY NO DUMPLING!")

print()

# ============================================
# SECTION 5: MULTIPLE INPUTS WITH TRY-EXCEPT
# ============================================
# Handling errors when asking for multiple things!

print("=== ORDER WITH ERROR HANDLING ===")

try:
    quantity = input("How many dumplings? ")
    num_dumplings = int(quantity)

    price_per_dumpling = 3
    total = num_dumplings * price_per_dumpling
    print(f" {num_dumplings} dumplings = ${total}")

except:
    print(" That's not a valid number!")
    print("   Please enter digits like 5 or 10")

print()

# ============================================
# SECTION 6: VALIDATING MENU CHOICES
# ============================================
# Make sure customer picks something on the menu!

print("=== MENU VALIDATION ===")

menu = ["pizza", "noodles", "dumplings"]
print(f"Menu: {', '.join(menu)}")

choice = input("What would you like? ").lower()

if choice in menu:
    print(f" One {choice} coming up!")
else:
    print(f" '{choice}' is not on the menu!")
    print("   Please choose from the menu!")

print()

# ============================================
# SECTION 7: DIVISION BY ZERO (Sharing Food!)
# ============================================
# Can't divide by zero - handle it!

print("=== SHARING TIM TAMS ===")

try:
    tim_tams_text = input("How many Tim Tams? ")
    tim_tams = int(tim_tams_text)

    friends_text = input("How many friends to share with? ")
    friends = int(friends_text)

    if friends == 0:
        print(" Can't share with 0 friends!")
        print("   You get to eat them all yourself! ")
    else:
        tim_tams_per_friend = tim_tams / friends
        print(f"Each friend gets {tim_tams_per_friend} Tim Tams!")

except:
    print(" Please enter valid numbers!")

print()

# ============================================
# SECTION 8: SIMPLE ORDER SYSTEM WITH ERROR HANDLING
# ============================================

print("=== PO'S ORDER SYSTEM ===")

menu_prices = {
    "pizza": 15,
    "noodles": 12,
    "dumplings": 10
}

# Show menu
print("\nMenu:")
for item, price in menu_prices.items():
    print(f"  {item.title()}: ${price}")

# Get dish choice
dish = input("\nWhat would you like? ").lower()

if dish not in menu_prices:
    print(f" We don't have '{dish}'!")
else:
    # Get quantity with try-except
    quantity_text = input("How many? ")

    try:
        quantity = int(quantity_text)

        # Calculate total
        price_per_item = menu_prices[dish]
        total = price_per_item * quantity

        print(f"\n Order: {quantity} x {dish.title()} = ${total}")

        # Get payment
        payment_text = input(f"How much money do you have? $")

        try:
            payment = int(payment_text)

            if payment >= total:
                # Payment successful!
                change = payment - total
                print(f"\n Payment successful!")
                print(f" Total: ${total}")
                print(f" Change: ${change}")
                print("\n Skadoosh! Enjoy your meal!")
            else:
                # NO MONEY NO FOOD!
                shortage = total - payment
                print(f"\n NO MONEY NO FOOD!")
                print(f"   You need ${shortage} more dollarydoos!")

        except:
            print(" That's not valid money!")

    except:
        print(" That's not a valid number!")

