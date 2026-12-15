# Worked example
# Suppose entering a blank learner name creates an empty record. Add a check that rejects names whose stripped value is empty, then test both '' and ' '. Also confirm 'Ada' still works; a fix should not break normal data.

# Practise
# Take your learner-progress script, test blank input, a missing learner ID and negative minutes, then fix the most important failures.
''' def normalize_learner_name(raw_name: str) -> str:
    """Reject blank or whitespace-only learner names."""
    cleaned = raw_name.strip()
    if not cleaned:
        raise ValueError("Learner name cannot be blank.")
    return cleaned


def get_learner_id(record: dict) -> str:
    """Return learner ID or a safe fallback when missing or blank."""
    learner_id = str(record.get("id", "")).strip()
    return learner_id if learner_id else "MISSING-ID"


def calculate_total_minutes(minutes_list: list[int]) -> int:
    """Sum non-negative session minutes and reject negative values."""
    total = 0
    for minutes in minutes_list:
        if minutes < 0:
            raise ValueError(f"Negative study minutes are not allowed: {minutes}")
        total += minutes
    return total


def format_progress_line(record: dict) -> str:
    """Build a summary line for one learner record."""
    learner_id = get_learner_id(record)
    name = normalize_learner_name(record.get("name", ""))
    sessions = record.get("sessions", [])
    total = calculate_total_minutes(sessions)
    return f"[{learner_id}] {name}: {total} minutes"


# --- Verification tests (normal case + regression tests for the 3 bugs) ---
# 1. Normal case: valid record with 'Ada'
ada_record = {"id": "L01", "name": "Ada", "sessions": [20, 30]}
assert format_progress_line(ada_record) == "[L01] Ada: 50 minutes"

# 2. Blank input ('' and ' ') rejected
for blank_name in ("", "   "):
    try:
        normalize_learner_name(blank_name)
        raise AssertionError(f"Expected ValueError for blank name {blank_name!r}")
    except ValueError:
        pass

# 3. Missing learner ID handled safely
missing_id_record = {"name": "Tunde", "sessions": [15, 25]}
assert format_progress_line(missing_id_record) == "[MISSING-ID] Tunde: 40 minutes"

# 4. Negative minutes rejected
try:
    calculate_total_minutes([20, -5, 10])
    raise AssertionError("Expected ValueError for negative minutes")
except ValueError:
    pass

print("All Day 30 checks passed.")'''



"""A simple study session tracker.

Allows users to record study durations, view their sessions,
calculate total study time, and review their learning progress.
"""


def calculate_total(study_minutes):
    """Return the total number of study minutes."""
    return sum(study_minutes)


def original_total(study_minutes):
    """Calculate total study time using the original manual method."""
    total_minutes = 0

    for session_minutes in study_minutes:
        total_minutes += session_minutes

    return total_minutes


def get_session_minutes():
    """Collect and validate a study session duration."""
    while True:
        try:
            session_minutes = int(input("Enter study duration in minutes: "))

            if session_minutes < 0:
                print("Error: Duration cannot be negative.")
                continue

            return session_minutes

        except ValueError:
            print("Error: Please enter a whole number.")


def display_sessions(study_minutes):
    """Display all recorded study sessions."""
    if not study_minutes:
        print("No study sessions recorded yet.")
        return

    print("\nRecorded Study Sessions:")

    for session_number, session_minutes in enumerate(
        study_minutes, start=1
    ):
        print(f"Session {session_number}: {session_minutes} minutes")


def display_total(study_minutes):
    """Display total study time and compare both calculation methods."""
    total_minutes = calculate_total(study_minutes)
    old_total = original_total(study_minutes)

    print(f"\nTotal study time: {total_minutes} minutes")

    if total_minutes == old_total:
        print("Verification successful: Both methods return the same result.")
    else:
        print("Verification failed: Results do not match.")


def display_menu():
    """Display the available program options."""
    print("\n===== STUDY SESSION TRACKER =====")
    print("1. Add study session")
    print("2. View all study sessions")
    print("3. Calculate total study time")
    print("4. Exit")


def run_study_tracker():
    """Run the study session tracker."""
    study_minutes = []

    while True:
        display_menu()
        menu_option = input("Choose an option (1-4): ").strip()

        if menu_option == "1":
            session_minutes = get_session_minutes()
            study_minutes.append(session_minutes)

            print(f"Successfully recorded {session_minutes} minutes.")

        elif menu_option == "2":
            display_sessions(study_minutes)

        elif menu_option == "3":
            display_total(study_minutes)

        elif menu_option == "4":
            print("Thank you for using the Study Session Tracker.")
            break

        else:
            print("Invalid choice. Please select an option from 1 to 4.")


def run_tests():
    """Test the original and refactored calculation methods."""
    test_cases = [
        [],
        [10],
        [20, 30, 15],
        [0, 0],
        [60, 120, 45]
    ]

    for study_minutes in test_cases:
        old_result = original_total(study_minutes)
        new_result = calculate_total(study_minutes)

        assert old_result == new_result, (
            f"Test failed for input: {study_minutes}"
        )

    assert calculate_total([]) == 0
    assert calculate_total([20, 30, 15]) == 65
    assert calculate_total([10]) == 10

    print("All tests passed successfully!")


if __name__ == "__main__":
    run_tests()
    run_study_tracker()

    
