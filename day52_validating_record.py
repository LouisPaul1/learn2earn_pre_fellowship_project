'''
Worked example
A session record needs a known learner ID, non-empty topic, date formatted as YYYY- MM- DD and non-negative integer minutes. For {'learner_id':'L99','minutes':-10}, validation must fail even if other fields look correct. Return an understandable reason.
Practise
Write a validate_session function that checks a fictional session record and returns a clear result.
'''
def validate_session(session):
    # Check if learner_id is present and not empty
    if 'learner_id' not in session or not session['learner_id']:
        return "Validation failed: learner_id is missing or empty."
    
    # Check if topic is present and not empty
    if 'topic' not in session or not session['topic']:
        return "Validation failed: topic is missing or empty."
    
    # Check if date is present and correctly formatted
    if 'date' not in session:
        return "Validation failed: date is missing."
    try:
        year, month, day = map(int, session['date'].split('-'))
        if len(session['date'].split('-')) != 3 or year < 0 or month < 1 or month > 12 or day < 1 or day > 31:
            return "Validation failed: date format is incorrect. Expected YYYY-MM-DD."
    except ValueError:
        return "Validation failed: date format is incorrect. Expected YYYY-MM-DD."
    
    # Check if minutes is a non-negative integer
    if 'minutes' not in session or not isinstance(session['minutes'], int) or session['minutes'] < 0:
        return "Validation failed: minutes must be a non-negative integer."
    
    return "Validation successful."



# Test 1: Valid session
session1 = {
    "learner_id": "L01",
    "topic": "Python",
    "date": "2026-12-14",
    "minutes": 30
}

# Test 2: Negative minutes
session2 = {
    "learner_id": "L99",
    "topic": "Python",
    "date": "2026-12-14",
    "minutes": -10
}

# Test 3: Missing learner ID
session3 = {
    "topic": "Python",
    "date": "2026-12-14",
    "minutes": 20
}

print(validate_session(session1))
print(validate_session(session2))
print(validate_session(session3))

'''
from datetime import datetime

def validate_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_session(session):
    # Check if learner_id is present and not empty
    if 'learner_id' not in session or not session['learner_id']:
        return "Validation failed: learner_id is missing or empty."

    # Check if topic is present and not empty
    if 'topic' not in session or not session['topic']:
        return "Validation failed: topic is missing or empty."

    # Check if date is present and correctly formatted
    if 'date' not in session:
        return "Validation failed: date is missing."

    if not validate_date(session['date']):
        return "Validation failed: date format is incorrect. Expected YYYY-MM-DD."

    # Check if minutes is a non-negative integer
    if 'minutes' not in session or type(session['minutes']) != int or session['minutes'] < 0:
        return "Validation failed: minutes must be a non-negative integer."

    return "Validation successful."


# Test 1: Valid session
session1 = {
    "learner_id": "L01",
    "topic": "Python",
    "date": "2026-12-14",
    "minutes": 30
}

# Test 2: Negative minutes
session2 = {
    "learner_id": "L99",
    "topic": "Python",
    "date": "2026-12-14",
    "minutes": -10
}

# Test 3: Missing learner ID
session3 = {
    "topic": "Python",
    "date": "2026-12-14",
    "minutes": 20
}

print(validate_session(session1))
print(validate_session(session2))
print(validate_session(session3))
'''
