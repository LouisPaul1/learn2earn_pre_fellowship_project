# Worked example
# Define def double(x): return x * 2. Calling double(15) returns 30; it does not print unless you request print(double(15)). For study totals, a function can return a number so a report or another function can use it.

# Practise
# Write calculate_total(minutes_list) and reached_target(total, target). Print their return values outside the functions.

def calculate_total(minutes_list):
    return sum(minutes_list)

def reached_target(total, target):
    return total >= target

# Example usage
study_minutes = [30, 45, 60, 20]
total_minutes = calculate_total(study_minutes)
target_minutes = 150

print("Total study minutes:", total_minutes)
print("Has reached target?", reached_target(total_minutes, target_minutes))

# scenario_Two

def calculate_total(minutes_list: list[int]) -> int:
    """Return the sum of study minutes from a list."""
    total = 0
    for minutes in minutes_list:
        total += minutes
    return total


def reached_target(total: int, target: int) -> bool:
    """Return True if total study minutes meet or exceed target."""
    return total >= target


# Sample learner session data (normal and empty/zero cases)
ada_sessions = [25, 35, 15]
ada_target = 60

tunde_sessions = []
tunde_target = 45

ada_total = calculate_total(ada_sessions)
ada_met_target = reached_target(ada_total, ada_target)

tunde_total = calculate_total(tunde_sessions)
tunde_met_target = reached_target(tunde_total, tunde_target)

print("Ada total minutes:", ada_total)
print("Ada reached target:", ada_met_target)
print("Tunde total minutes:", tunde_total)
print("Tunde reached target:", tunde_met_target)