restaurant_name = "Po's Awesome Aussie Dumplings"

print("=" * 40)
print(f"     {restaurant_name}")
print("=" * 40)

customer_name = input("Greetings, What is your name? ")

print(f"\nWelcome, {customer_name} to our wonderful dumpling restaurant.")
customer_toppings = []
toppings = ["vegemite", "kangaroo", "tim-tam", "fairy-bread", "sprinkles",]
cost_of_topping = 5.00
cost_of_each_dumpling_bowl = 6.00

print("Please pick as many toppings as you like. ")
print(f"Dumpling Bowl cost ${cost_of_each_dumpling_bowl} each.")
print(f"Toppings per Dumpling Bowl cost ${cost_of_topping} each.")
print("Press Enter without a number to finish selecting toppings.")
print("The Available Toppings are: ")
count = 0
for topping in toppings:
    print(f"{count} - {topping}")
    count += 1

### Lets ask the user what they want on the Dumpling order - Toppings.
while True:
    topping_number = input(f"What topping do you want (enter 0-{len(toppings) - 1})? ")

    try:
        # Check if user wants to exit
        if topping_number.strip() == "":
            break
        topping_number = int(topping_number)

        # Validate the input is within range
        if topping_number < 0 or topping_number >= len(toppings):
            print(
                f"Warning: {topping_number} is not a valid option. Please choose between 0 and {len(toppings)}.")
            continue

        # Add the selected topping
        customer_toppings.append(toppings[topping_number])

        if len(toppings) >= 3:
            print("Wow that's a lot of toppings, are you sure?")
        else:
            print(f"Selected toppings are {toppings}")
    except:
        pass

print(f"Thank you {customer_name}, you have selected the following yummy toppings: {customer_toppings}")
asked_to_continue = input("do you wish to continue (no or yes)? ")
if asked_to_continue.lower().strip() == "no" or asked_to_continue.lower().strip() == "n":
    exit()

number_of_dumpling_bowls = 0
while True:
    try:
        number_of_dumpling_bowls = input("How many orders of Dumpling Bowls with these toppings do you want? ")
        number_of_dumpling_bowls = int(number_of_dumpling_bowls)
        break
    except:
        pass

how_many_toppings = len(customer_toppings)
cost_of_each_dumpling_bowl_with_toppings = cost_of_each_dumpling_bowl + (how_many_toppings * cost_of_topping)
subtotal = number_of_dumpling_bowls * cost_of_each_dumpling_bowl_with_toppings
gst = subtotal * 0.10 # 10% for gst
total = subtotal + gst
print()
print(f"Each Dumpling Bowl costs: ${cost_of_each_dumpling_bowl}")
print(f"Number of Dumpling Bowls: {number_of_dumpling_bowls}")
print(f"Cost per Dumpling Bowl with toppings: ${cost_of_each_dumpling_bowl} + ({how_many_toppings} x ${cost_of_topping}) = ${cost_of_each_dumpling_bowl_with_toppings}")
print()
print(f"Subtotal: {number_of_dumpling_bowls} Dumpling Bowls × ${cost_of_each_dumpling_bowl_with_toppings} = ${subtotal}")
print("."*10)
print(f"GST = ${subtotal} × 0.10 = ${gst}")
print("="*10)
print(f"Total = ${subtotal} + ${gst} = ${total}")
print()
print(f"That will be a total of ${total}")
print()

money = input("How much money do you have? ")
money = float(money)
if money >= total:
    print("You can buy the Noodles! Bonzer!\n")
else:
    print("No Noodles for you, mate\n")