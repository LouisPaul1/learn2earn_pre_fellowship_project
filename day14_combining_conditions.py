#A valid session might require minutes >= 0 and topic.strip() ! = ''. If minutes = 30 and topic = ' ', the session is invalid because the topic is empty after cleaning. Write the two checks separately and combine them with and.

# Practice
# Create a study-session eligibility rule using two conditions; then rewrite a nested if statement using a clear guard condition.

study_minutes = 30
topic = 'Combining Conditions'

# Check if the study session is valid based on the two conditions
if study_minutes >= 0 and topic.strip() != '':
    print("The study session is valid.")
else:
    print("The study session is invalid.")
    