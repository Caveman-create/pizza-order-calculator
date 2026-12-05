#Pizza order Cost calculator

# 1. Get order details from the customer


pizza_size = input("Enter the size of the pizza (small, large): ")

toppings = int(input("How many toppings would you like to add? "))

delivery_distance = float(input("Enter the delivery distance in miles: "))



# 2. Calculate the base price of the Pizza 

if pizza_size == "small":
    base_price = 8
elif pizza_size == "large":
    base_price = 12
else:
    print("Invalid pizza size")
    base_price = 0

# 3. Calculate the cost of toppings

topping_cost = toppings * 1

# 4. Calculate the delivery fee

if delivery_distance == 0:
  delivery_fee = 0
elif delivery_distance <= 5:
    delivery_fee = 2
else: 
    delivery_fee = 2 + (delivery_distance - 5) * 1

# 5. Calculate the total cost of the orders 

total_cost = base_price + topping_cost + delivery_fee

# 6. Display the final bill (output)

print("\n--------Pizza order receipt--------")
print(f"Pizza size: {pizza_size}")
print(f"Pizza cost: ${base_price:.2f}")
print(f"Toppings cost: ${topping_cost:.2f}")
print(f"Delivery fee: ${delivery_fee:.2f}")
print(f"Total cost: ${total_cost:.2f}")

