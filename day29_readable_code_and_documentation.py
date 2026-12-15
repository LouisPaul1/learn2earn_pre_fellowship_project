# Readable Code and Documentation
# Worked example
# Replace t = 0 with total_minutes = 0. Move duplicated total calculations into one function. Test the original and updated versions with the same input to confirm both return identical results.

# Practise
# Improve an older script by renaming unclear variables, removing duplication and adding a short description of its purpose.

'''In Python, assert is a built-in keyword used to check if a condition is True.

If the condition is True, Python does nothing and moves on to the next line.

If the condition is False, Python stops immediately and raises an AssertionError.

Think of it as a automated sanity check: "I claim this must be true right here—if it isn't, stop and alert me."'''

"""Manage and report a collection of study session durations in minutes."""


def calculate_total(study_minutes):
    """Return the total study time in minutes."""
    return sum(study_minutes)


def original_total(study_minutes):
    """Calculate a total using the original, less descriptive implementation."""
    total = 0
    for minutes in study_minutes:
        total += minutes
    return total


def read_session_minutes():
    """Prompt for a valid whole-number session duration."""
    try:
        session_minutes = int(input("Enter the duration of the study session in minutes: "))
        if session_minutes < 0:
            print("Study duration cannot be negative.")
            return None
        return session_minutes
    except ValueError:
        print("Please enter a valid whole number for the duration.")
        return None


def show_menu():
    """Display the available study-log actions."""
    print("\nMenu:")
    print("1. Add a study session duration")
    print("2. List all study session durations")
    print("3. Show total study time")
    print("4. Exit")


def run_study_log():
    """Run the interactive study-duration log."""
    study_minutes = []

    while True:
        show_menu()
        menu_option = input("Choose an option (1-4): ").strip()

        if menu_option == "1":
            session_minutes = read_session_minutes()
            if session_minutes is not None:
                study_minutes.append(session_minutes)
                print(f"Added {session_minutes} minutes.")

        elif menu_option == "2":
            if not study_minutes:
                print("No study sessions recorded yet.")
            else:
                print("Study session durations:")
                for session_number, session_minutes in enumerate(study_minutes, start=1):
                    print(f"{session_number}. {session_minutes} minutes")

        elif menu_option == "3":
            print(f"Total study time: {calculate_total(study_minutes)} minutes")

        elif menu_option == "4":
            print("Exiting the program.")
            break

        else:
            print("Invalid option. Please choose a number between 1 and 4.")


if __name__ == "__main__":
    test_values = [20, 30, 15]
    assert original_total(test_values) == calculate_total(test_values)
    assert calculate_total([]) == 0
    run_study_log()
    