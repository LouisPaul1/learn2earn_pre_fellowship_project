import json
'''
Worked example
Try to open study_data.json. If FileNotFoundError occurs, start with an empty list and let the user add the first record. If json.JSONDecodeError occurs, display a message and avoid writing over the corrupted file until it is inspected.
Practise
Create load_data and save_data helpers. Start with an empty collection when a file is missing; report invalid JSON without destroying it.
'''

def load_data(filename):
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print("File not found. Starting with an empty collection.")
        return []
    except json.JSONDecodeError:
        print("Invalid JSON in file. Please inspect the file.")
        return None

def save_data(data, filename):
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)

records = load_data(filename = 'study_data.json')

if records is not None:
    print(records)
    