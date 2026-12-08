DAY TWO(2)



What are the inputs and outputs of a basic calculator?



Inputs:

&#x09;Numbers (operands) and mathematical operators (such as +, -, ×, ÷).



Outputs:

&#x09;The calculated numerical result, or an error message if the operation is invalid (like dividing by zero).



Why is -2 passengers an abnormal input in a fare system?



Because a passenger count represents real people, which must be a positive whole number, a negative count is physically impossible and would cause the system to calculate a nonrealistic negative fare if left unchecked.





CASE TYPE	INPUT(FARE\_PER\_PERSON, PASSENGERS)	RULES APPLIED	EXPECTED OUTPUT

1\. Normal Case	1000, 5	user positive input: multiply

1000 \* 5	5000

2\. Boundary case	1000, 0	Zero Passengers: Trip rejected as at least 1 passenger is required	Expected output: "At least one passenger is required"

3\. Invalid Case	1000, -2	Negative count violet our program rules	Expected Output: Invalid passenger count(-2)



DAY THREE(3)

&#x09;

Tracing two examples:



Example 1 (study\_minutes = 40, target\_minutes = 60):

Since 40 is not greater than or equal to 60, the condition is false, so it skips the first branch and displays "Keep practising".



Example 2 (study\_minutes = 60, target\_minutes = 60):

Since 60 is equal to 60, the condition is true, so it displays "Target met".



Knowledge Check Answers:



&#x09;Why should we use >= instead of >?

If our goal for time to study is 60 minutes and we actually studied for 60 minutes, meeting our target, Using > would only count 61 minutes or more, which would unfairly tell someone who met their exact goal to "Keep practising".



&#x09;Can you describe the entire algorithm without mentioning Python?

Yes, just take the learner's study minutes and their target minutes, check if the study minutes are at least equal to the target, and print "Target met" if they are, or "Keep practising" if they aren't. The whole point of pseudocode is to lay out the logic in plain English before worrying about Python's rules.



START

&#x20; READ study\_minutes

&#x20; READ target\_minutes



&#x20; IF study\_minutes >= target\_minutes THEN

&#x20;   DISPLAY "Target met"

&#x20; OTHERWISE

&#x20;   DISPLAY "Keep practising"

&#x20; END IF

END





DAY FOUR(4)



A. Knowledge Check Answers

&#x09;Which part can you test without a user interface?



We can calculate Total and Check Progress. We can test the math and goal checking logic directly with sample numbers (for example, 60 minutes studied against a 60-minute target) before building any menu or screens.



&#x09;What information must pass from recording a session to calculating progress?



The Learner ID (so the system knows who studied) and the minutes studied (so the system knows how much to add to their total).



B. Five Small Actions \& Their Inputs (Completion Evidence)



i. Add or Accept Learners



What it does:

&#x09; Creates a profile for a new learner.



Inputs needed:

&#x09;Learner name, Learner ID, and daily study goal (in minutes).



ii. Record Session



What it does:

&#x09;Logs a study session after the learner finishes studying.



Inputs needed:

&#x09;Learner ID and minutes studied.



iii. Calculate Total



What it does:

&#x09; Adds up all the minutes a learner has studied so far.



Inputs needed:

&#x09; Learner ID and their list of logged study minutes.



&#x20;iv. Check Progress



What it does:

&#x09;Checks if the learner has reached their daily study goal.



Inputs needed:

&#x09;Total minutes studied and daily study goal.



v. Display Report



What it does:

&#x09;Shows the learner's total minutes and whether they met their goal.



Inputs needed:

&#x09;Learner name, total minutes studied, daily goal, and progress status.





DAY FIVE(5)



&#x09;Knowledge check



Which details must be saved to calculate totals?

&#x09;a. To calculate total time or total sessions, We must save duration\_minutes(time spent studying)

&#x09;b. learner\_id (to group totals by learner).

&#x09;c. topic also lets us calculate totals per category or subject.



2\. Name one interesting detail that can safely be left out.

geographical location of study (Whether the session happened at home or on\\in transit, it may be irrelevant)





A simple reusable record design plus two example records.



user = {

&#x20; "record\_id": "string",

&#x20; "learner\_id": "string",

&#x20; "session\_type": "study | reading",

&#x20; "topic": "string",

&#x20; "date": "YYYY-MM-DD",

&#x20; "duration\_minutes": "integer",

&#x20; "completed": "boolean"

}



Why this works:

&#x20;Pattern Recognition \& Abstraction, Both activities share learner\_id, topic, date, and duration\_minutes.

Adding session\_type lets one model distinguish between study and reading sessions, while distracting details such as location, noise level, or device type are abstracted out.



Example 1:Study session



user = {

&#x20; "record\_id": "SES-001",

&#x20; "learner\_id": "LRN-013",

&#x20; "session\_type": "study",

&#x20; "topic": "Patterns and Abstraction",

&#x20; "date": "2026-12-03",

&#x20; "duration\_minutes": 55,

&#x20; "completed": true

}

&#x09;

Example 2: Reading session



user = {

&#x20; "record\_id": "SES-002",

&#x20; "learner\_id": "LRN-013",

&#x20; "session\_type": "reading",

&#x20; "topic": "Computational thinking and problem solving",

&#x20; "date": "2026-12-03",

&#x20; "duration\_minutes": 30,

&#x20; "completed": true

}



DAY SIX(6)



Practise



&#x20;Five-Step Algorithm

Initialize:

&#x09;Set total\_minutes = 0 and accept a list of three daily study-minute entries.



Check for empty input:

&#x09;If the list has no entries, stop immediately and output 0.



Validate each entry:

&#x09;Loop through the entries one at a time and check whether the entry is a number; if it is text, skip it and record a validation warning.



Apply the filter rule:

&#x09;If the number is 0 or greater, add it to total\_minutes; if it is negative (less than 0), ignore it.



Return output:

&#x09;After checking all entries, return total\_minutes.



Three Test Predictions



NORMAL CASE	Input:    \[40, -15, 25]

Trace:    Start at 0 -> add 40 -> skip -15 (40) -> add 25 (65)

Expected: 65

EMPTY IIPUT CASE	Input:    \[]

Trace:    List is empty -> loop does not run -> total remains 0

Expected: 0

INVALID INPUT CASE	Input:    \[40, "twenty", 15]

Trace:    Start at 0 -> add 40 (40) -> skip "twenty" (non-numeric) -> add 15 (55)

Expected: 55 (with "twenty" skipped and flagged as invalid)



What is the empty-input result?

&#x09;Because the total starts at 0, an empty input (list (\[])) has no values to process, so the result stays 0 without crashing the program.

2\. If a value is text rather than a number, what rule would you document?

&#x09;The program Checks whether each entry is a valid number before comparing or adding it. If a value is text (non-numeric),it will ignore it and log a validation warning (or stop and report an invalid-input error) so the algorithm never attempts to do math on text.





DAY SEVEN(7)

&#x09;Python executes instructions in sequence. The print function shows information in the terminal.

Python runs instructions in the order you write them, provided the syntax is valid. The terminal displays output from print, but the program is simply a file of instructions. Being able to run and rerun your own code is the first practical milestone.



What is the difference between source code and terminal output?

Source code are set of instructions to the computer (the file that contains written Python instructions we created and save (such as hello.py is an example of a source code)). Terminal output is the environment that displays output when our source code are executed. it is the result displayed on our screen when Python runs those instructions (such as the text printed by print()).



2\. What would happen if you forgot the closing parenthesis?

We would experience Syntax error. Python would fail to run our script and raise a SyntaxError



Execution Note (Run Twice)

First run:

&#x09;i created ans Saved hello.py, I opened the terminal in the project folder, and ran python3 hello.py. The terminal printed the greeting, the learning goal, and 15.

Second run:

&#x09; Updated the calculation from 5 + 10 to 20 + 25 in hello.py, saved the file, and ran python hello.py again. The terminal output immediately updated the final line from 15 to 45, confirming the script executes sequentially from top to bottom.



DAY EIGHT(8)

&#x20; Variables name values. Strings, integers, floats and booleans represent different kinds of information.

A variable is a name that refers to a value. We have different variable types, a piece of text behaves differently from a number. An integer can represent minutes; a float can represent an average; a boolean can represent True or False or whether a target was reached.



Why should minutes be numeric?

&#x09;Storing minutes as a numeric value (int or float, like 45) rather than text (str, like '45') tells Python to treat it as a quantity instead of a sequence of characters



2\. What does False represent in this example?

&#x09;False is a boolean (bool) value representing that the learner's target or session is not yet completed.



**DAY NINE(9)**

**INPUT FUNCTION:**

&#x20;The input function returns text even when the user types digits. Convert the text before arithmetic, and distinguish a valid number from invalid text. You will learn graceful error handling later; for now, observe the problem and describe it.

Worked example

If the user enters 90, then minutes = int(input('Minutes: ')) makes minutes an integer. Calculating minutes / 60 produces 1.5 hours. Entering 'ninety' causes a ValueError. That failure is predictable rather than mysterious.



Why does 90 entered through input initially count as text?

&#x09;Python's input() function always returns everything typed in the terminal as a string (str) ('90'), because it reads raw keyboard characters without assuming whether the user meant a word, code, or number. We need to explicitly convert it with int() or float() before doing math.

How can the program explain the expected input?

&#x09;We are to include clear instructions and an example directly inside the input() prompt message, for instance: input("Enter study duration in minutes (numbers only, e.g. 90): ") or print a short instruction line right before asking for input.



**Completion Evidence**

&#x09;Working Valid-Input Case

Input:  240

Code:   minutes = int("240") -> 240; hours = 240 / 60

Output: Study duration in hours: 4hours



**Invalid-Input Failure**

Test input: ninety



**Observed behavior:**

When int(input(...)) receives non-numeric text like 'ninety', Python stops immediately and raises a ValueError: invalid literal for int() with base 10: 'ninety'. Why it happens: int() can only convert strings made of valid numeric digits; because 'ninety' contains alphabetic characters, the conversion fails predictably before the division (minutes / 60) ever runs.



**DAY TEN(10)**

&#x20; **OPERATORS AND COMPARISONS**

Arithmetic changes numbers; comparisons and boolean expressions evaluate conditions as true or false.

Arithmetic operators include +, -, \*, / and %. Comparisons such as >, == and >= produce booleans.

What is the output of 9 % 2?



What is the output of 9 % 2?

&#x09;% is the modulo (remainder) operator. Dividing 9 by 2 gives 4 with a remainder of 1.So our output will be 1



How is == different from =?



= is the assignment operator, it stores a value inside a variable (for example, target = 60 assigns the number 60 to target).



== is the equality comparison operator, it checks whether two values are equal and returns a boolean (True or False), without changing either value (for example, 75 == 60 evaluates to False).





**DAY ELEVEN(11)**

&#x20; **STRINGS AND CLEAR OUTPUT**

Strings can be combined, trimmed, split and formatted. Readable output helps users understand a program. Strings hold text. strip removes extra spaces at both ends, lower helps compare text regardless of case, and f-strings insert values into readable messages.



Why clean user input before saving it?

&#x09;Cleaning input (such as removing extra leading/trailing spaces with .strip() and standardizing letter casing with .lower()) prevents duplicate records (" Ada " vs "Ada"), ensures consistent matching when searching or comparing identifiers, and keeps stored labels neat and predictable.

What is the purpose of the f before the string?

&#x09;The f marks an f-string (formatted string literal), which tells Python to evaluate any variables or expressions inside curly braces {} and insert their values directly into the text string for clean, readable output.

raw\_name = input("Enter learner name: ")

minutes = 45



cleaned\_name = raw\_name.strip().title()

report = f"Learner Report: {cleaned\_name} completed {minutes} minutes of focused study today."



print(report)



**DAY TWELVE(12)**

&#x20; **CHECKPOINT: FARE CALCULATOR**



Name the invalid-input rule.

&#x09;Rule: If the entered number of passengers is zero or negative (0 or less), reject the input and display "Passenger count must be positive"

Can another learner explain your code from the variable names alone?

&#x09;Yes, variable names like fixed\_fare, passenger\_count, and total\_fare clearly describe what each value represents (the ticket price per person, the number of riders, and the final calculated cost) without needing extra comments.



Test Case 1 (passenger\_count = 4 — normal multi-passenger case):

Input:  4

Output: Total transport fare for 4 passenger(s): 1000



Test Case 2 (passenger\_count = 1 — single-passenger boundary case):

Input:  1

Output: Total transport fare for 1 passenger(s): 250



Test Case 3 (passenger\_count = 0 — invalid zero/negative input case):

Input:  0

Output: Passenger count must be positive





**DAY13**

**Decisions, Loops and Collections**



**Knowledge check**

Why is checking 'study\_minutes >= 0' first too broad?

&#x09;In my code, checking study\_minutes >= 0 at the top catches every valid study time, starting with 0, 30, 60, and even 75. Because Python stops at the first True condition, placing study\_minutes >= 0 first prevents the program from ever reaching the more specific branches for "In Progress" or "Completed". Putting study\_minutes == 0 first keeps zero separate from positive study\_minutes

Which branch should run for exactly the target?

&#x09;The Completed branch (study\_minutes >= study\_target) should run when study\_minutes equals or greater than study\_target. I used >= instead of > to ensure that hitting the exact study goal (like 60 out of 60 minutes) counts as "Completed" rather than falling back to "In Progress".



test scenarios:

&#x09;Test 1 — Not Started

(study\_minutes = 0, study\_target = 60):

Matches the if study\_minutes == 0: branch

Outputs "Student has not started or completed any minutes.".



Test 2 — In Progress

(study\_minutes = 30, study\_target = 60):

Skips study\_minutes == 0 and study\_minutes >= target, reaching the else: branch

Outputting "Student has not met their target but is in progress.".



Test 3 — Completed

(study\_minutes = 75, study\_target = 60):

Tests the exact target boundary on elif study\_minutes >= target:

Outputs "Student has met or exceeded their target, congratulations!".



**Day 20**

**Tuples and Ordered Data**



**Knowledge Check Answers**

What does 'immutable' mean?

It means that once an object is created in memory, its contents cannot be changed, added to, or removed.



Would a learner's changing checklist fit a tuple or a list?

A list, because tasks are regularly added, edited, and checked off.





\# Example 1: Tuple for a fixed subject-and-code pair (immutable)

course = ("Python Foundations", "PY101")



\# Example 2: List for changing learning goals (mutable)

learning\_goals = \["Master variables", "Write clean loops"]

learning\_goals.append("Build reusable functions")

learning\_goals.remove("Master variables")



print("Course Record (Tuple):", course)

print("Current Goals (List):", learning\_goals)



Why course is a Tuple: A course title and its official code ("Python Foundations", "PY101") form a fixed, paired record that should stay constant throughout the program. Using a tuple protects it from accidental modification (attempting course\[0] = "Java" raises a TypeError).



Why learning\_goals is a List: A learner's goals evolve over time—new goals are added with .append() and completed ones are removed.



Key Difference: Tuples are immutable (cannot be altered after creation) and represent fixed structures, whereas lists are mutable (items can be added, updated, or removed in place) and represent dynamic collections.

