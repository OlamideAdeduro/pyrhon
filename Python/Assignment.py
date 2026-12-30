
# My Travel Ticket Counter

print("================================")
print("     MY TRAVEL TICKET COUNTER")
print("================================")

# 1. Store booking details
passenger_name = "LIZ"
destination = "Scotland"
number_of_tickets = 2

# 2. Store ticket prices
ticket_price_1 = 100.00
ticket_price_2 = 110.00

# 3. Calculate total ticket cost
total_cost = ticket_price_1 + ticket_price_2

print("\n--- BOOKING DETAILS ---")
print("Passenger:", passenger_name)
print("Destination:", destination)
print("Number of tickets:", number_of_tickets)
print("Total ticket cost: £", total_cost)

# 4. Compare ticket prices
print("\n--- PRICE COMPARISON ---")

if ticket_price_1 > ticket_price_2:
    print("Ticket 1 is more expensive.")
elif ticket_price_1 < ticket_price_2:
    print("Ticket 2 is more expensive.")
else:
    print("Both tickets cost the same.")

# 5. Work with text
print("\n--- PASSENGER MESSAGE ---")
message = "Have a safe journey, " + passenger_name + "!"
print(message)

print("Destination in uppercase:", destination.upper())

# 6. Swap two ticket prices
print("\n--- SWAPPING TICKET PRICES ---")

print("Before swapping:")
print("Ticket 1: £", ticket_price_1)
print("Ticket 2: £", ticket_price_2)

# Temporary variable stores the first price
temp = ticket_price_1
ticket_price_1 = ticket_price_2
ticket_price_2 = temp

print("\nAfter swapping:")
print("Ticket 1: £", ticket_price_1)
print("Ticket 2: £", ticket_price_2)

print("\nThank you for using My Travel Ticket Counter!")
