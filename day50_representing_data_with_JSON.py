import json

'''
Worked example
A record {'id': 'L01', 'name': 'Ada', 'minutes': 30} can be saved with json.dump and loaded with json.load. After restarting the script, check that the ID and minutes still match. Use invented data, not actual students' records.
Practise
Convert three fictional learner records into JSON, then load them back into Python.
'''

student_records = [  {'id': 'L01', 'name': 'Ada', 'minutes': 30},
                     {'id': 'L02', 'name': 'louis', 'minutes': 55},
                     {'id': 'L03', 'name': 'Charlie', 'minutes': 70}]


# Saving the record to a JSON file

with open('student_records.json','w') as file:
   json.dump(student_records, file, indent=4)

# loading the record back into Python with json.load
with open('student_records.json', 'r') as file:
    loaded_record = json.load(file)
for record in loaded_record:
    print(record)
    