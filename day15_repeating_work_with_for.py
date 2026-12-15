# Repeating Work with For Loops
# Worked example
#For minutes in [20, 30, 40], begin total = 0. After the first iteration total is 20, then 50, then 90. Use for minutes in durations: total += minutes. Printing inside the loop shows the changing value; printing after shows the final result.

#Practise
# Use a for loop to display each item in a fictional topic list and calculate the total minutes from [20, 30, 40].

durations = [20, 30, 40]
total = 0

for minutes in durations:
    total += minutes


print(f"Total study minutes: {total}")
