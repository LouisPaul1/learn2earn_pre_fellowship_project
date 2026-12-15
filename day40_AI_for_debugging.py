'''
Worked example
Suppose a function should count 0 as a valid duration but uses if minutes: which skips zero. Show the short function, expected count of 2 for [0, 10], actual count of 1 and the test. Ask for a question that reveals the faulty assumption.

Practise
Present a small failing function to AI and ask it to identify possible causes without rewriting your code. Test the suggestion yourself.
'''
# My original code (Before fixing)
def count_positive_durations(durations):
    count = 0

    for minutes in durations:
        if minutes:
            count += 1

    return count


study_minutes = [0, 10, 20,50,101,30, 0, 60, 70, 0, 90, 100]

print(count_positive_durations(study_minutes))

'''
What I asked AI

My Python code should count zero as a valid study duration, but it only counts positive values. I used if minutes: to check the values. Please identify the possible cause of the error and give me a hint to correct it without rewriting my entire code.

My corrected code (After fixing)
'''
def count_positive_durations(durations):
    count = 0

    for minutes in durations:
        if minutes >= 0:  # Changed the condition to include zero
            count += 1

    return count

study_minutes = [0, 10, 20, 50, 101, 30, 0, 60, 70, 0, 90, 100]
print(count_positive_durations(study_minutes))
