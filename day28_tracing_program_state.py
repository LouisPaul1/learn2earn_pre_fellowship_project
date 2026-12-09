# Worked example
# With values [10, 15, -4, 20] and the rule 'ignore negatives', the accumulator goes 0 → 10 → 25 → 25 → 45. Record each step, including the skipped negative entry. Compare your trace with actual printed debug values.

# Practise
# Write a table showing how total changes while processing [10, 15, -4, 20] under a rule that ignores negatives.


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
