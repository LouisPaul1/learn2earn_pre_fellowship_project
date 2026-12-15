# Build five expressions comparing a learner's completed minutes with a target. Predict their results before running them.
target_minutes = 90
completed_minutes = 120

# Expression 1: Greater than which true
result1 = completed_minutes > target_minutes

# Expression 2: Less than
result2 = completed_minutes < target_minutes

# Expression 3: Equal to
result3 = completed_minutes == target_minutes

# Expression 4: Not equal to
result4 = completed_minutes != target_minutes

# Expression 5: Greater than or equal to
result5 = completed_minutes >= target_minutes

# Print the results
print(f"Completed minutes: {completed_minutes}")
print(f"Target minutes: {target_minutes}")
print(f"Greater than: {result1}")
print(f"Less than: {result2}")
print(f"Equal to: {result3}")
print(f"Not equal to: {result4}")
print(f"Greater than or equal to: {result5}")
