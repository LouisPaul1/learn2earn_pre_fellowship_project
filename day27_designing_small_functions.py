# Worked example
# A calculator can use read_passengers(), calculate_total(fare, count) and show_receipt(total). You can test calculate_total(250, 3) and expect 750 without involving a keyboard or terminal prompt.

# Practise
# Refactor a previous menu or calculator into at least three functions for input, calculation and reporting.

# Separate fare calculator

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

