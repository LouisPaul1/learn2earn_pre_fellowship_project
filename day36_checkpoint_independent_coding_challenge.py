'''
Worked example
For sessions [20, 0, 35], total minutes is 55, valid entries is 3 and longest session is 35. If you choose to ignore negatives, [-5, 20] has one valid entry and total 20. Decide what 'longest' means when the list is empty.

Practise
Build a function that analyses a list of study sessions and reports total minutes, valid sessions and the longest session; define your policy for invalid entries.
'''
def analyse_sessions(sessions):
    total_minutes = 0
    valid_sessions = 0
    longest_session = 0

    for session in sessions:
        if session >= 0:
            total_minutes = total_minutes + session
            valid_sessions = valid_sessions + 1

            if session > longest_session:
                longest_session = session

    return {
        "total_minutes": total_minutes,
        "valid_sessions": valid_sessions,
        "longest_session": longest_session
    }


print(analyse_sessions([20, 0, 35]))
print(analyse_sessions([-5, 20]))
print(analyse_sessions([10, 15, 25]))
print(analyse_sessions([]))
print(analyse_sessions([-5, -10, 0]))
