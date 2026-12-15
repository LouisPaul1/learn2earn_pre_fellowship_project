'''
Worked example
Using with open('goals.txt', 'w') as file: file.write('Practise loops') saves text. Later, with open('goals.txt') as file: print(file.read()) retrieves it. Be careful: write mode 'w' can replace existing content.
Practise
Write three fictional learning goals to a text file, close the program and read them back.
'''
# creating three fictional learning goals
learning_goals = [
    "Practise Python functions",
    "Understand comparison operators, loops and dictionaries",
    "Practice how to read and write text files"
]

with open('goals.txt', 'w') as file:
    for goal in learning_goals:
        file.write(goal + '\n')

with open('goals.txt') as file:
    print(file.read())
    
