# Passenger Fare Calculator (Code)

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

## The README explains the purpose of my program, its requirements, how to run it, the expected user input and the output it produces

I included an example showing how entering four passengers results in a total fare of $1000.
I also documented the input validation rules to explain how the program handles invalid entries such as zero, negative numbers and text.

## Passenger Fare Calculator

## Purpose

This Python program calculates the total passenger fare based on the number of passengers entered by the user.

It validates the input to ensure that the passenger count is a positive whole number before calculating the total cost.

## Prerequisites

- Python 3 installed on your computer.
- A terminal or command prompt.
- Basic knowledge of running Python scripts.

## How to Run

1. Open your terminal.
2. Navigate to the folder containing the Python file.
3. Run the following command: on bash or terminal

```bash
python day46_documenting_projects.py
```

1. Enter the number of passengers when prompted.

## Example Interaction

**Input:**

```text
Enter the number of passengers: 4
```

**Expected Output:**

```text
Total cost: $1000
```

## Input Validation

The program accepts only positive whole numbers.

Examples:

- `4` – Accepted
- `1` – Accepted
- `0` – Rejected
- `-3` – Rejected
- `abc` – Rejected

The program displays an error message and asks for another input when the entry is invalid.

## How the Calculation Works

The fare per passenger is $250.

For 4 passengers:

250 × 4 = 1000

Therefore, the total cost is $1000.

## Author: Louis Paul

Python Beginner Practice Project
Passenger Fare Calculator
