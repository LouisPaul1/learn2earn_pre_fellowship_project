# Explanation
# A good progress report combines data structures with small functions. Decide exactly how to treat missing study records and ensure every printed total matches the input rather than a guessed number.

# Worked example
# Suppose Ada has sessions [20, 30] and Ben has []. total_minutes(Ada) should be 50 while total_minutes(Ben) should be 0. A report function can loop through learners, call the calculation function and format the result.

# Practise
# Build a program that stores three fictional learner records and prints each learner's total minutes using functions and dictionaries.

def calculate_total(minutes_list):
    """Return the sum of study minutes from a list."""
    if not minutes_list:
        return 0
    return sum(minutes_list)


def total_minutes(learner):
    """Return a learner's total minutes, treating missing sessions as none."""
    return calculate_total(learner.get("sessions", []))


def print_report(learners):
    """Print each learner's name and total study minutes."""
    for learner in learners:
        name = learner.get("name", "Unnamed Learner")
        print(f"{name}: {total_minutes(learner)} minutes")


learners = [
    {"name": "Ada", "sessions": [20, 30]},
    {"name": "Ben", "sessions": []},
    {"name": "Grace", "sessions": [15, 25, 10]},
]


if __name__ == "__main__":
    print_report(learners)

 #scenario_two

def total_minutes(learner: dict) -> int:
    """Return total study minutes for a learner record, defaulting missing/empty sessions to 0."""
    sessions = learner.get("sessions", [])
    total = 0
    for minutes in sessions:
        total += minutes
    return total


def format_learner_summary(learner: dict) -> str:
    """Format a single learner's progress summary line."""
    name = learner.get("name", "Unknown Learner")
    total = total_minutes(learner)
    return f"{name}: {total} minutes"


def build_progress_report(learners: list[dict]) -> list[str]:
    """Build report lines for all learners in order."""
    lines = []
    for learner in learners:
        lines.append(format_learner_summary(learner))
    return lines


learners = [
    {"name": "Ada", "sessions": [20, 30]},
    {"name": "Ben", "sessions": []},
    {"name": "Chidi", "sessions": [15, 25, 10]},
]

for line in build_progress_report(learners):
    print(line)