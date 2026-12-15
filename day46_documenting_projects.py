
def read_passengers():
    """Read a positive number of passengers."""
    while True:
        try:
            count = int(input("Enter the number of passengers: "))
            if count > 0:
                return count
            print("Passenger count must be positive")
        except ValueError:
            print("Please enter a whole number")


def calculate_total(fare, count):
    """Calculate the total fare."""
    return fare * count


def show_receipt(total):
    """Display the total fare."""
    print(f"Total cost: ${total}")


fixed_fare = 250
passenger_count = read_passengers()
total = calculate_total(fixed_fare, passenger_count)
show_receipt(total)

