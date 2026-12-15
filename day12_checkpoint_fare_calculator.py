# Worked example
# With fare = 250 and passengers = 4, total should be 1000. With passengers = 0, display 'Passenger count must be positive' instead of calculating a normal fare. With passengers = 1, total is 250. Check all three.
# Build a simple transport-fare calculator using number of passengers and a fixed fare. Print total cost and reject a zero or negative passenger count with a clear message.
fixed_fare = 250
passenger_count = int(input("Enter the number of passengers: "))

if passenger_count <= 0:
    print("Passenger count must be positive")
else:
    total_fare = fixed_fare * passenger_count
    print(f"Total cost: ${total_fare}")
    