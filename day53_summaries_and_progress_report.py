'''
Worked example
Ada has sessions of 20 and 40 minutes and a target of 100. Her total is 60 and progress is 60%. Ben has no sessions; his total is 0. An invalid target of zero must be handled before calculating a percentage.
Practise
Write a function that calculates total study minutes per learner and displays progress toward a target.
'''
def calculate_progress(sessions, target):
    # Check if target is valid
    if target <= 0:
        return "Invalid target: Target must be a positive integer."
    
    # Calculate total minutes
    total_minutes = sum(session['minutes'] for session in sessions)
    
    # Calculate progress percentage
    progress_percentage = (total_minutes / target) * 100
    
    return total_minutes, progress_percentage

# Calculate progress percentage
    progress_percentage = (total_minutes / target) * 100

    return total_minutes, progress_percentage


# Learner records
learners = [
    {"id": "L01", "name": "Ada", "target": 100},
    {"id": "L02", "name": "Ben", "target": 120},
    {"id": "L03", "name": "Charlie", "target": 150}
]

# Study session records
sessions = [
    {"learner_id": "L01", "minutes": 20},
    {"learner_id": "L01", "minutes": 40},
    {"learner_id": "L03", "minutes": 50},
    {"learner_id": "L03", "minutes": 30}
]

# Calculate and display progress
for learner in learners:
    learner_sessions = []

    for session in sessions:
        if session["learner_id"] == learner["id"]:
            learner_sessions.append(session)

    result = calculate_progress(learner_sessions, learner["target"])

    print("Learner:", learner["name"])

    if isinstance(result, str):
        print(result)
    else:
        total, percentage = result
        print("Total study minutes:", total)
        print("Progress:", round(percentage, 2), "%")

    print('-' * 30)
    