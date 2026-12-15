'''
Worked example
Ask AI for five tests of a function that validates learner IDs. It might propose blank IDs, duplicates and unusual spacing. Decide whether IDs are case sensitive and whether whitespace is allowed. Run each proposed case in Python and record any disagreement.

Practise
Ask AI for five boundary or invalid test cases for a Python function. Predict the outcome of each before running them.
'''
def validate_learner_id(learner_id):
    if learner_id.lower().strip() == "":
        return False
    else:
        return True


test_ids = ["L01", "", "   ", "L02", " L01 ", 'l01']

for learner_id in test_ids:
    print(learner_id, validate_learner_id(learner_id))
    