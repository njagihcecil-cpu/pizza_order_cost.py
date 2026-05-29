# Pizza Order Cost Calculator
# This program calculates the total cost of a pizza order

# Step 1: Get user inputs
size = input("Enter pizza size (small or large): ")
toppings = int(input("Enter number of extra toppings: "))
distance = float(input("Enter delivery distance in miles: "))

# Step 2: Calculate base pizza cost
if size == "small":
    base_cost = 8
elif size == "large":
    base_cost = 12

# Step 3: Calculate topping cost
topping_cost = toppings * 1

# Step 4: Calculate delivery fee
if distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5) * 1

# Step 5: Calculate total cost
total = base_cost + topping_cost + delivery_fee

# Step 6: Display the result
print(f"Pizza size: {size}")
print(f"Toppings: {toppings}")
print(f"Delivery distance: {distance} miles")
print(f"Total cost: ${total}")