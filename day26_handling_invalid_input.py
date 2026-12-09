# Worked example
# Use try: minutes = int(input('Minutes: ')) followed by except ValueError: print('Please enter whole minutes'). Then check minutes >= 0. Enter 'abc' to see the message and enter 25 to test normal operation.

# Practise
# Make a duration-entry function that retries after non-numeric text but accepts a valid non-negative integer.

def prompt_study_duration(prompt: str = "Minutes: ") -> int:
    """Prompt until the user enters a valid non-negative integer duration."""
    while True:
        raw_value = input(prompt).strip()
        try:
            minutes = int(raw_value)
        except ValueError:
            print("Please enter whole minutes (for example, 25).")
            continue

        if minutes < 0:
            print("Study duration cannot be negative. Please enter 0 or more minutes.")
            continue

        return minutes


# Example usage with a fictional learner record
learner_record = {"id": "L01", "name": "Ada"}
learner_record["minutes"] = prompt_study_duration("Ada's study minutes: ")
print(f"Saved {learner_record['minutes']} minutes for {learner_record['name']}.")

# scenario_Two

def enter_duration():
    """Prompt until the user enters a valid non-negative whole number."""
    while True:
        try:
            minutes = int(input("Minutes: "))
        except ValueError:
            print("Please enter whole minutes.")
            continue

        if minutes < 0:
            print("Minutes cannot be negative.")
            continue

        return minutes


if __name__ == "__main__":
    duration = enter_duration()
    print(f"Recorded duration: {duration} minutes")