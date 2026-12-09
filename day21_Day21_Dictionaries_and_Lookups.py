# Worked example
# learner = {'id': 'L01', 'name': 'Ada', 'minutes': 45}. learner['name'] returns Ada. learner.get('goal', 0) returns 0 when no goal exists. The second form helps you decide a safe default explicitly.

# Practise
# Create two fictional learner dictionaries and retrieve their names and study targets. Use get for a missing field.
from email.policy import default


learner_one = {'id': 'L01', 'name': 'Ada', 'minutes': 45, 'goal': 60}
learner_two = {'id': 'L02', 'name': 'Grace', 'minutes': 30,}

# Retrieve names and study targets (using .get() for missing fields)
print(learner_one["name"], learner_one.get("goal",0))
print(learner_two["name"], learner_two.get("goal", 0))

# scenario_two

# Handling missing key without crashing

def lookup_learner_goal(learner: dict) -> str:
    """Safely retrieve a learner's name and study goal without raising KeyError."""
    learner_id = learner.get("id", "UNKNOWN")
    name = learner.get("name", "Unnamed Learner")
    goal = learner.get("goal", 0)
    return f"[{learner_id}] {name} -> Goal: {goal} mins"


# Normal case: all expected keys are present
valid_learner = {"id": "L01", "name": "Ada", "minutes": 45, "goal": 60}

# Missing-key case: 'goal' is omitted
missing_goal_learner = {"id": "L03", "name": "Zainab", "minutes": 25}

print(lookup_learner_goal(valid_learner))
print(lookup_learner_goal(missing_goal_learner))
# Design decision: Using .get("goal", 0) instead of learner["goal"] prevents KeyError when a record omits an optional field, making the default (0 minutes) explicit and predictable.

