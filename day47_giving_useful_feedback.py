
'''
Code Review and Constructive Feedback  

 Self Review of My Python Code
My program processes a list of numbers, ignores negative values, adds non_negative values and displays the running total after each step.

Two Constructive Review Observations
1: The code handles negative values correctly
Feedback:
The program checks whether each value is negative before adding it to the running total. This prevents negative values from affecting the calculation. The action variable also makes it clear whether a value was added or ignored.
Evidence:
For the input -4, the program displays ignored negative and keeps the total at 25.

2: The program displays a clear step-by-step result
Feedback:
The use of enumerate() and the table format makes it easier to understand how the total changes after each value is processed. This is helpful for checking the program's logic and identifying mistakes.
Evidence:
The output shows the running total changing from 0 to 10, then 25, remaining 25 for the negative value, and finally becoming 45.

3. One Proposed Improvement
Improvement:
I could improve the program by moving the calculation into a function so that it can be reused with different lists of numbers instead of being written directly in the main program.
'''

values = [10, 15, -4, 20]
total = 0

print("Step | Value | Action          | Total")
print("-----|-------|-----------------|------")
print(f"{0:^4} | {'-':^5} | {'start':^15} | {total:^5}")

for step, value in enumerate(values, start=1):
    if value < 0:
        action = "ignored negative"
    else:
        total += value
        action = "added"

    print(f"{step:^4} | {value:^5} | {action:^15} | {total:^5}")

# Improved version with a function
def calculate_total(values):
    total = 0
    print("Step | Value | Action          | Total")
    print("-----|-------|-----------------|------")
    print(f"{0:^4} | {'-':^5} | {'start':^15} | {total:^5}")

    for step, value in enumerate(values, start=1):
        if value < 0:
            action = "ignored negative"
        else:
            total += value
            action = "added"

        print(f"{step:^4} | {value:^5} | {action:^15} | {total:^5}")
    return total
# Example usage
values = [10, 15, -4, 20]
total = calculate_total(values)
print(f"Final total: {total}")
