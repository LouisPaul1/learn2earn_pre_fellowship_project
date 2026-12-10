'''
Worked example
Ask an AI tutor for five Python questions, one at a time, on functions, loops and dictionaries. Answer without notes. After each answer, request feedback and a brief explanation; then independently verify any code example by running it.

Practise
Take a five-question AI-generated Python quiz with no answers shown first; then review and correct your responses. Write an AI-use note.'''

'''1: Functions
 What is the purpose of a Python function?
A function is a reusable block of code that performs a specific task. It helps us organise our code and avoid repeating the same instructions.

1: Functions
 What is the purpose of a Python function?
A function is a reusable block of code that performs a specific task. It helps us organise our code and avoid repeating the same instructions.

Example:
def add_numbers(a, b):
    return a + b

print(add_numbers(5, 3))

output: 8

2: Loops
numbers = [10, 20, 30]
total = 0

for number in numbers:
    total = total + number

print(total)
 What will this code print, and why?
it will print 60, because the loop goes through each number in the list and adds it to total.

3: Dictionaries
 What does .items() allow you to access when looping through a dictionary?
 .items() method allows us to access both the key and its corresponding value in a dictionary.

Example:
study_minutes = {
    "Python": 30,
    "AI": 20
}

for subject, minutes in study_minutes.items():
    print(f"{subject}: {minutes}")
output:
Python: 30
AI: 20

4: Debugging
Question: What is the difference between these two conditions?
if minutes > 0: and if minutes >= 0:

(minutes > 0 accepts) only positive numbers. Zero is not accepted whereas (minutes >= 0 accepts) zero and positive numbers. Negative numbers are not accepted.
Example: If minutes = 0, the first condition is False, while the second condition is True.

5: Responsible AI
Why should you test AI-generated Python code before using or submitting it?
 AI-generated code may contain errors, incorrect logic or misunderstand the requirements. Testing helps confirm that the code produces the expected result and works according to the task instructions.
'''