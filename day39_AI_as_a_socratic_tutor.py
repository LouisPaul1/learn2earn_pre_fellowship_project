'''
Worked example
Prompt an AI assistant: 'Help me design a function that counts positive values. Ask one question at a time and give hints; do not write the code.' A useful first question is 'What should happen for zero?' After answering, write pseudocode yourself.

Practise
Ask AI to teach for loops one question at a time without giving the full solution. Answer at least three questions in your own words.
'''
study_minutes = {
    'first_session': 20,
    'second_session': 30,
    'third_session': 40
}

total_minutes = 0

for identifier, minutes in study_minutes.items():
#for identifier, minutes in enumerate(study_minutes.values()):
    total_minutes = total_minutes + minutes
    print(f'{identifier}:--> {minutes} minutes')

print(f'Total study minutes: {total_minutes}')




'''study_topics = ["AI engineering", "for loops", "counting positive values", "pseudocode", "Socratic method"]

for itemised, topic in enumerate(study_topics):
  print(f'{itemised + 1}. {topic}')'''
