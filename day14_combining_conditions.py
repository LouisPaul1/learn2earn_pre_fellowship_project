#A valid session might require minutes >= 0 and topic.strip() ! = ''. If minutes = 30 and topic = ' ', the session is invalid because the topic is empty after cleaning. Write the two checks separately and combine them with and.

# Practice
# Create a study-session eligibility rule using two conditions; then rewrite a nested if statement using a clear guard condition.

study_minutes = 30
study_topic = 'Combining Conditions'

# Check if the study session is valid based on the two conditions
if study_minutes >= 0 and study_topic.strip() != '':
    print("The study session is valid.")
else:
    print("The study session is invalid.")
    
'''study_minutes = 30
study_topic = "Python Functions"

# Check the two conditions separately
valid_minutes = study_minutes >= 0
valid_topic = study_topic.strip() != ""

# Combine both conditions
if valid_minutes and valid_topic:
    print("Valid study session")
else:
    print("Invalid study session")'''