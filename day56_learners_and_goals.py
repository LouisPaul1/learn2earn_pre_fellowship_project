'''
Worked example
Create learners = [{'id':'L01','name':'Ada'}]. Adding L01 again should fail even if the new name is different. Setting a target of 90 for L01 should work; setting a target of -30 or a target for an unknown ID should fail.
Practise
Implement functions to add learners and set learning goals. Reject blank names, duplicate IDs and non-positive targets.
'''

# Store learners and goals
learners = []
goals = []


# Function to add a learner
def add_learner(learner_id, name):

    # Check for blank name
    if name.strip() == "":
        return "Error: Learner name cannot be blank."

    # Check for duplicate ID
    for learner in learners:
        if learner["id"] == learner_id:
            return "Error: Learner ID already exists."

    # Save learner
    learner = {
        "id": learner_id,
        "name": name
    }

    learners.append(learner)
    return "Learner added successfully."


# Function to set a learning goal
def set_goal(learner_id, target):

    # Check if learner exists
    for learner in learners:
        if learner["id"] == learner_id:

            # Check if target is positive
            if type(target) != int or target <= 0:
                return "Error: Target must be a positive integer."

            goal = {
                "learner_id": learner_id,
                "target": target
            }

            goals.append(goal)
            return "Learning goal saved successfully."
        
    return "Error: Learner ID not found."


# Add two example learners
print(add_learner("L01", "Ada"))
print(add_learner("L02", "Ben"))

# Set valid learning goals
print(set_goal("L01", 100))
print(set_goal("L02", 120))

# Three validation checks
print(add_learner("L03", "   "))  # Blank name
print(add_learner("L01", "John"))  # Duplicate ID
print(set_goal("L02", 0))         # Non-positive target

# Display saved records
print("\nLearners:")
print(learners)

print("\nLearning Goals:")
print(goals)

