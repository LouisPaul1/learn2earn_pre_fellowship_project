'''
Worked example
After recording {'learner_id':'L01','minutes':25} and another session of 35, the total for L01 should be 60. A record for L99 should be rejected if L99 does not exist. Do not change totals when a rejected record is submitted.
Practise
Implement recording a session and showing total minutes per learner. Reject missing learner IDs and negative minutes.
'''


# Store learners, goals and sessions
learners = []
goals = []
sessions = []


# Function to add a learner
def add_learner(learner_id, name):

    if name.strip() == "":
        return "Error: Learner name cannot be blank."

    for learner in learners:
        if learner["id"] == learner_id:
            return "Error: Learner ID already exists."

    learner = {
        "id": learner_id,
        "name": name
    }

    learners.append(learner)
    return "Learner added successfully."


# Function to set a learning goal
def set_goal(learner_id, target):

    for learner in learners:
        if learner["id"] == learner_id:

            if type(target) != int or target <= 0:
                return "Error: Target must be a positive integer."

            goal = {
                "learner_id": learner_id,
                "target": target
            }

            goals.append(goal)
            return "Learning goal saved successfully."

    return "Error: Learner ID not found."


# Function to record a study session
def record_session(learner_id, topic, date, minutes):

    # Check learner ID
    if learner_id.strip() == "":
        return "Error: Learner ID cannot be empty."

    # Check if learner exists
    learner_found = False

    for learner in learners:
        if learner["id"] == learner_id:
            learner_found = True

    if not learner_found:
        return "Error: Learner ID not found."

    # Check topic
    if topic.strip() == "":
        return "Error: Topic cannot be empty."

    # Check date
    if date.strip() == "":
        return "Error: Date cannot be empty."

    # Check minutes
    if type(minutes) != int or minutes < 0:
        return "Error: Minutes cannot be negative."

    # Save session only after all checks pass
    session = {
        "learner_id": learner_id,
        "topic": topic,
        "date": date,
        "minutes": minutes
    }

    sessions.append(session)
    return "Session recorded successfully."


# Function to calculate total study minutes
def calculate_total_minutes(learner_id):

    total_minutes = 0

    for session in sessions:
        if session["learner_id"] == learner_id:
            total_minutes += session["minutes"]

    return total_minutes


# Function to show progress for each learner
def show_progress():

    for learner in learners:

        total = calculate_total_minutes(learner["id"])

        print("\nLearner:", learner["name"])
        print("Total study minutes:", total)


# Add two learners
print(add_learner("L01", "Ada"))
print(add_learner("L02", "Ben"))

# Set learning goals
print(set_goal("L01", 100))
print(set_goal("L02", 120))

# Record two valid sessions for Ada
print(record_session("L01", "Python", "2026-12-14", 25))
print(record_session("L01", "Functions", "2026-12-14", 35))

# Test rejected records
print(record_session("L99", "Python", "2026-12-14", 30))
print(record_session("L01", "Python", "2026-12-14", -10))
print(record_session("", "Python", "2026-12-14", 20))

# Display progress
print("\n===== STUDYCIRCLE PROGRESS =====")
show_progress()
