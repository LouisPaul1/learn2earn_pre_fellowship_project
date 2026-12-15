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



**Day 21**

**Dictionaries and Lookups**



**Knowledge Check**

When would .get be helpful?

Use .get(key, default) whenever a key might not exist in a dictionary and we want a safe fallback value instead of a KeyError crash. It is especially useful for optional profile fields, missing record attributes, or uninitialized counters (like goal or study\_target).



Why might learner IDs be safer than names for identifying records?

Names are not unique, different learners can share the same name and people can also update or spell their names differently. A unique learner ID (such as "L01") reliably points to one specific record without collisions or ambiguity.



**Handling missing key without crashing**



def lookup\_learner\_goal(learner: dict) -> str:

&#x20;   """Safely retrieve a learner's name and study goal without raising KeyError."""

&#x20;   learner\_id = learner.get("id", "UNKNOWN")

&#x20;   name = learner.get("name", "Unnamed Learner")

&#x20;   goal = learner.get("goal", 0)

&#x20;   return f"\[{learner\_id}] {name} -> Goal: {goal} mins"





\# Normal case: all expected keys are present

valid\_learner = {"id": "L01", "name": "Ada", "minutes": 45, "goal": 60}



\# Missing-key case: 'goal' is omitted

missing\_goal\_learner = {"id": "L03", "name": "Zainab", "minutes": 25}



print(lookup\_learner\_goal(valid\_learner))

print(lookup\_learner\_goal(missing\_goal\_learner))

Design decision: Using .get("goal", 0) instead of learner\["goal"] prevents KeyError when a record omits an optional field, making the default (0 minutes) explicit and predictable.



**Day22**

**Sets and Duplicates**



**Knowledge Check**

What information is lost when converting a list to a set?



Duplicates / frequency counts: Any repeated elements are collapsed into a single entry, so you can no longer tell how many times an item appeared.



Sequence / positional order: Sets are unordered collections, so you lose the original order of items and cannot access elements by index (e.g., unique\_topics\[0] will raise a TypeError).



What problem is a set well suited to?



Deduplication: Quickly stripping repeated values out of a collection to get distinct items (e.g., unique topics, unique learner IDs, or unique tags).



Fast membership testing: Checking whether an item exists in a collection (item in my\_set) very efficiently, even when the dataset grows large.



**Day 23**

**Functions with Parameters**



**Knowledge Check**

What is the difference between return and print?



return exits the function and hands a value back to the caller so other variables, conditions, or functions can use that data. It does not display anything on screen by itself.



print displays text or values to the console/output for humans to see, but returns None to the caller—meaning you generally cannot reuse a print call's output as computed data elsewhere in your program.



What parameters would a target-checking function need?



It needs two parameters: the achieved amount (e.g., total minutes or score) and the goal threshold to compare against (e.g., target minutes or target score).



Functions \& outputs:



calculate\_total(\[25, 35, 15]) returns 75; reached\_target(75, 60) returns True.



calculate\_total(\[]) returns 0; reached\_target(0, 45) returns False.



Design decision: Keeping calculate\_total and reached\_target focused on returning values rather than printing inside the functions lets you test each rule independently and reuse the returned total or boolean in reports or summaries later.



**Day 24**

**Checkpoint: Learner Progress Summary**



**Knowledge Check**

How is a dictionary different from the list inside it?



A dictionary represents a structured record using named key-value pairs (such as "name" mapped to "Ada" and "sessions" mapped to \[20, 30]), so fields are looked up by meaning rather than position.



The list inside it ("sessions") is an ordered sequence of individual session durations (such as \[20, 30]) that you iterate through to sum up minutes.



How would you test a learner with no sessions?



Pass a learner record whose "sessions" list is empty (\[])—or where "sessions" is missing—into total\_minutes(...) and build\_progress\_report(...), and verify that the function returns 0 and prints 0 minutes rather than guessing a number or raising an error.



**Day 25**

**Reading Tracebacks**

**Knowledge Check**

What information does the last line of a traceback provide?

It states the exception type (for example, ValueError, IndexError, or TypeError) and an explanatory message describing what went wrong at the failure point.



How can you make a failing example shorter?

Strip away unrelated loops, extra variables, file reads, or full program setup until only the minimal lines needed to reproduce the exact same error remain.



Practice: Triggering \& Fixing ValueError, IndexError, and TypeError

Using short learner session snippets

**A. ValueError**

Failing snippet:



Example

learner\_minutes = int("twenty-five")

Cause: "twenty-five" is a non-numeric word rather than digit characters (like "25"), so int() cannot parse it as a base-10 integer.



Correction:



learner\_minutes = int("25")



**B. IndexError**

Failing snippet:



Example:

learner\_sessions = \[20, 30]

third\_session = learner\_sessions\[2]

Cause: learner\_sessions has two items (valid indices 0 and 1), so index 2 is outside the valid range.



Correction:

learner\_sessions = \[20, 30]

if len(learner\_sessions) > 2:

&#x20;   third\_session = learner\_sessions\[2]

else:

&#x20;   third\_session = 0



**C. TypeError**

Failing snippet:



Example:

learner\_minutes = "30"

bonus\_minutes = 15

total\_minutes = learner\_minutes + bonus\_minutes

Cause: learner\_minutes is a str ("30") while bonus\_minutes is an int (15), and Python's + operator cannot add a string and an integer directly.



Correction:



learner\_minutes = int("30")

bonus\_minutes = 15

total\_minutes = learner\_minutes + bonus\_minutes



**Day 26**

**Handling Invalid Input**



**Knowledge Check**

Why should you handle ValueError specifically?

ValueError specifically signals that int(...) received a value of the right general type (str) with invalid content (like "abc"), which is an expected input-parsing mistake we can ask the user to retry. Catching a bare except: or broad Exception can hide unrelated bugs (such as a NameError or TypeError in our own code) or swallow interruption signals like KeyboardInterrupt.



Should a negative integer be accepted as a study duration?

No. A study duration represents elapsed time or session length, which cannot be negative, accepting a negative number would corrupt session totals and goal comparisons. A duration of 0 (for a skipped or zero-minute check-in) can be valid if non-negative is defined as minutes >= 0, while anything less than 0 should be rejected and re-prompted.



**Day 27**

**Designing Small Functions:**





def read\_passengers():

&#x20;   """Read a positive number of passengers."""

&#x20;   while True:

&#x20;       try:

&#x20;           count = int(input("Enter the number of passengers: "))

&#x20;           if count > 0:

&#x20;               return count

&#x20;           print("Passenger count must be positive")

&#x20;       except ValueError:

&#x20;           print("Please enter a whole number")





def calculate\_total(fare, count):

&#x20;   """Calculate the total fare."""

&#x20;   return fare \* count





def show\_receipt(total):

&#x20;   """Display the total fare."""

&#x20;   print(f"Total cost: ${total}")





fixed\_fare = 250

passenger\_count = read\_passengers()

total = calculate\_total(fixed\_fare, passenger\_count)

show\_receipt(total)



**scenario\_two**



def read\_session\_minutes(prompt: str = "Session minutes: ") -> int:

&#x20;   """Input: collect and validate non-negative session minutes from the user."""

&#x20;   while True:

&#x20;       raw\_value = input(prompt).strip()

&#x20;       try:

&#x20;           minutes = int(raw\_value)

&#x20;       except ValueError:

&#x20;           print("Enter whole minutes (for example, 25).")

&#x20;           continue



&#x20;       if minutes < 0:

&#x20;           print("Minutes cannot be negative. Enter 0 or more.")

&#x20;           continue



&#x20;       return minutes





def calculate\_total\_minutes(session\_minutes: list\[int]) -> int:

&#x20;   """Calculation: sum session minutes without touching input() or print()."""

&#x20;   total = 0

&#x20;   for minutes in session\_minutes:

&#x20;       total += minutes

&#x20;   return total





def show\_progress\_report(learner\_name: str, session\_minutes: list\[int], total: int) -> None:

&#x20;   """Reporting: format and display the summary for the user."""

&#x20;   print(f"Learner: {learner\_name}")

&#x20;   print(f"Sessions: {session\_minutes}")

&#x20;   print(f"Total study time: {total} minutes")





def main() -> None:

&#x20;   learner\_name = "Ada"

&#x20;   sessions = \[

&#x20;       read\_session\_minutes("Session 1 minutes: "),

&#x20;       read\_session\_minutes("Session 2 minutes: "),

&#x20;   ]

&#x20;   total = calculate\_total\_minutes(sessions)

&#x20;   show\_progress\_report(learner\_name, sessions, total)





if \_\_name\_\_ == "\_\_main\_\_":

&#x20;   main()



**Knowledge Check**

Which function needs user input?

read\_session\_minutes() needs user input because its single job is reading and validating raw keyboard input via input(). Neither calculate\_total\_minutes() nor show\_progress\_report() calls input().



Which function can be tested without input or printing?

calculate\_total\_minutes(session\_minutes) can be tested directly by passing a list (such as calculate\_total\_minutes(\[25, 35]) expecting 60, or calculate\_total\_minutes(\[]) expecting 0) and asserting the return value, no terminal prompts or print() statements required.



**Day 28**

**Tracing Program State:**



**Step | Value | Action          | Total**

**-----|-------|-----------------|------**

&#x20; **0  |   -   |      start      |   0**

&#x20; **1  |  10   |      added      |  10**

&#x20; **2  |  15   |      added      |  25**

&#x20; **3  |  -4   | ignored negative |  25**

&#x20; **4  |  20   |      added      |  45**



**Knowledge check**

Why did total stay 25 during one iteration?

In Step 3 (value = -4), the condition if value < 0: evaluates to True, so the code enters the if branch and sets action = "ignored negative" instead of executing else: total += value. Because no value is added to total on that iteration, total remains 25 (the value accumulated after Step 2) before Step 4 adds 20 to bring total to 45.



How would the total change if negatives were accidentally included?

If negative numbers were added instead of ignored (for example, changing if value < 0: so that total += value still runs on -4), then in Step 3 total would update from 25 to 21 (25 + (-4)), and in Step 4 it would finish at 41 (21 + 20) instead of 45—reducing the final total by 4 because -4 was added into the accumulator.



**Day 29**

**Readable Code and Documentation:**



**BEFORE:**



**m1 = \[20, 30]**

**t = 0**

**for x in m1:**

&#x20;   **t += x**

**print("Ada:", t)**



**m2 = \[15, 25, 10]**

**t = 0**

**for x in m2:**

&#x20;   **t += x**

**print("Chidi:", t)**



**AFTER:**



**"""Summarize study session minutes for learners without repeating total logic."""**





**def sum\_study\_minutes(session\_minutes: list\[int]) -> int:**

&#x20;   **"""Return total study minutes from a list of session durations."""**

&#x20;   **total\_minutes = 0**

&#x20;   **for minutes in session\_minutes:**

&#x20;       **total\_minutes += minutes**

&#x20;   **return total\_minutes**





**def main() -> None:**

&#x20;   **learner\_sessions = \[**

&#x20;       **("Ada", \[20, 30]),**

&#x20;       **("Chidi", \[15, 25, 10]),**

&#x20;   **]**



&#x20;   **# Reuse one total calculation so scoring rules stay in a single place.**

&#x20;   **for learner\_name, session\_minutes in learner\_sessions:**

&#x20;       **total\_minutes = sum\_study\_minutes(session\_minutes)**

&#x20;       **print(f"{learner\_name}: {total\_minutes}")**





**if \_\_name\_\_ == "\_\_main\_\_":**

&#x20;   **main()**



**Knowledge Check:**

How can a refactor introduce a new bug?

A refactor can introduce a new bug when structural edits accidentally alter behavior or edge cases—for example, changing a comparison operator, dropping a filter condition (such as ignoring negative numbers), reusing or resetting the wrong variable, or changing how an empty list or missing value is handled.



Which test proves that behaviour did not change?

Running both the original and updated versions on the exact same inputs—including normal cases (like \[20, 30] and \[15, 25, 10]) and edge/boundary cases (like \[] or a single session)—and verifying that they produce the exact same outputs (Ada: 50 and Chidi: 50, or 0 for empty input).



**Day 30**

**Checkpoint: Debugging Review**



**Knowledge Check**

Question 1: How can a refactor introduce a new bug?

A refactor can introduce a new bug when changes to the code structure accidentally alter its original logic or behaviour.

For example, changing a calculation, modifying a loop condition, using an incorrect variable, or removing a necessary validation check could cause the program to produce unexpected results.

Therefore, refactoring should be followed by testing to confirm that the original functionality remains intact.



Question 2: Which test proves that behaviour did not change?

A regression test that runs the original and refactored implementations with the same input and compares their results helps verify that behaviour has not changed.



For example:

assert original\_total(\[20, 30, 15]) == calculate\_total(\[20, 30, 15])

Both functions should return 65

This confirms equivalent results for that test input. Additional tests using different inputs provide stronger evidence that the refactoring preserved the original behaviour.



Before-and-After Comparison



|Description|Before Refactoring|After Refactoring|
|-|-|-|
|Variable name|total|total\_minutes|
|Calculation|Manual loop|Built-in sum()|
|Code readability|More steps required|Shorter and clearer|
|Reusability|Calculation logic repeated|Reusable function|
|Input \[20, 30, 15]|65|65|
|Behaviour|Original calculation|Same result confirmed|





**Day 31**

**Expected Results and Test Cases:**



Knowledge Check

&#x20;What is the difference between an expected and actual result?



The expected result is the outcome we predict or define before running a test, based on the function's requirements.



The actual result is the value the program produces when the test is executed.



Comparing both helps us determine whether the program behaves as intended.



&#x20;Why is an empty list a useful test?



An empty list is useful because it tests how a function behaves when it receives no data.



It helps identify hidden assumptions, such as whether the function requires at least one value to calculate a result.



For our calculate\_total() function, an empty list should return 0.



|TEST|INPUT|EXPECTED|ACTUAL|STATUS|
|-|-|-|-|-|
|CASE:1|\[120,240]|360|360|PASS|
|CASE:2|\[]|0|0|PASS|
|CASE:3|\[-300,105]|105|105|PASS|
|CASE:4|\[0,55]|55|55|PASS|
|CASE:5|\[-50,-28]|0|0|PASS|

&#x09;



**Day 32**

**First Automated Tests:**

**Knowledge Check**

Why should a test check a specific expected value?

Checking a specific expected value (such as 50 rather than just "not None" or "truthy") verifies that the function computes the exact right rule on that input and prevents a buggy formula from slipping through as a false pass.



What does the failure message tell you?

A pytest failure message tells you which test function failed, which assert line triggered the failure, the actual value returned by the code versus the expected value in the assertion (for example 50 vs 99), and the context of the inputs used.



A test file and the command used to run it.

COMMAND: pytest -m pytest -v



TEST OUTPUT:

PS C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects> python -m pytest -v

================================================================ test session starts ================================================================

platform win32 -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- C:\\Program Files\\Python315\\python.exe

cachedir: .pytest\_cache

rootdir: C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects

collected 2 items



test\_day32\_first\_automated\_test.py::test\_add\_minutes\_positive\_values PASSED                     \[ 50%]



test\_day32\_first\_automated\_test.py::test\_add\_minutes\_with\_zero PASSED                           \[100%]



================================================================= 2 passed in 0.60s =================================================================



**Day 33**

**Boundary and Invalid Cases:**

**Boundary cases include zero, empty collections and exactly-on-target values. Invalid cases deliberately break assumptions.**

**Knowledge Check**

What is the boundary value for a target of 60?



60 is the exact boundary value, that is the edge of the "target achieved" rule, typically tested right alongside its immediate neighbors (59 and 61) to confirm our comparison logic (such as greater than or equal to 60 vs. greater than 60) behaves as intended.



What is one invalid input that should be rejected?



Any input that violates the program's assumptions or rules, for example, negative minutes (-35), an empty learner name (such as "" or whitespace only), or a duplicate learner ID.



Before we write tests for the three practice cases on the page, we would first define what valid behaviour means for each one:



Target of 0: Decide whether a 0-minute goal is disallowed (rejected as invalid) or immediately counted as achieved when progress is 0 or more.



Empty learner name: Reject with a validation error or clear message, a learner record requires a non empty name.



Duplicate learner ID: Reject the duplicate entry (or prevent overwriting an existing learner) so each learner ID stays unique.



test\_out:



PS C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects> python -m pytest -v

=========================================================================== test session starts ============================================================================

platform win32 -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- C:\\Program Files\\Python315\\python.exe

cachedir: .pytest\_cache

rootdir: C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects

collected 5 items



test\_day32\_first\_automated\_test.py::test\_add\_minutes\_positive\_values PASSED                                                                                           \[ 20%]

test\_day32\_first\_automated\_test.py::test\_add\_minutes\_with\_zero PASSED                                                                                                 \[ 40%]

test\_day33\_boundary\_and\_invalid\_cases.py::test\_target\_achieved PASSED                                                                                                 \[ 60%]

test\_day33\_boundary\_and\_invalid\_cases.py::test\_validate\_name PASSED                                                                                                   \[ 80%]

test\_day33\_boundary\_and\_invalid\_cases.py::test\_check\_duplicate\_id PASSED                                                                                              \[100%]



============================================================================ 5 passed in 0.61s =============================================================================

PS C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects>



**Day 34**

**Regression Testing:**

**A regression test prevents a previously fixed bug from returning.**

**When a bug is fixed, a regression test preserves the example that originally failed. Every future change should keep that test passing. This practice is more reliable than simply remembering to 'be careful' next time.**

Knowledge Check

1\. Why test a normal case after fixing a failure?



To make sure the fix corrects the bug without breaking inputs that were previously working correctly. For example, after rejecting spaces-only names, we must confirm that "Ada" is still accepted.



2\. What would regression mean in this example?



Regression means a previously fixed bug returns. For example, a spaces-only learner name (" ") becomes accepted again, or negative study minutes stop raising ValueError.



my regression test and evidence that the suite passes.



PS C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects> python -m pytest -v

=========================================================================== test session starts ============================================================================

platform win32 -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- C:\\Program Files\\Python315\\python.exe

cachedir: .pytest\_cache

rootdir: C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects

collected 5 items



test\_day32\_first\_automated\_test.py::test\_add\_minutes\_positive\_values PASSED                                                                                           \[ 20%]

test\_day32\_first\_automated\_test.py::test\_add\_minutes\_with\_zero PASSED                                                                                                 \[ 40%]

test\_day33\_boundary\_and\_invalid\_cases.py::test\_target\_achieved FAILED                                                                                                 \[ 60%]

test\_day33\_boundary\_and\_invalid\_cases.py::test\_validate\_name PASSED                                                                                                   \[ 80%]

test\_day33\_boundary\_and\_invalid\_cases.py::test\_check\_duplicate\_id PASSED                                                                                              \[100%]



================================================================================= FAILURES =================================================================================

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ test\_target\_achieved \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

&#x20; def test\_target\_achieved():

&#x20;       assert target\_achieved(60, 60) == True

&#x20;       assert target\_achieved(59, 60) == False

&#x20;       assert target\_achieved(61, 60) == True

>       assert target\\\\\\\_achieved(-1, 60) == False

&#x20;              ^^^^^^^^^^^^^^^^^^^^^^^

fixed:

PS C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects> python -m pytest -v

=========================================================================== test session starts ============================================================================

platform win32 -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- C:\\Program Files\\Python315\\python.exe

cachedir: .pytest\_cache

rootdir: C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects

collected 6 items



test\_day32\_first\_automated\_test.py::test\_add\_minutes\_positive\_values PASSED                                                                                           \[ 16%]

test\_day32\_first\_automated\_test.py::test\_add\_minutes\_with\_zero PASSED                                                                                                 \[ 33%]

test\_day33\_boundary\_and\_invalid\_cases.py::test\_target\_achieved PASSED                                                                                                 \[ 50%]

test\_day33\_boundary\_and\_invalid\_cases.py::test\_negative\_minutes\_regression PASSED                                                                                     \[ 66%]

test\_day33\_boundary\_and\_invalid\_cases.py::test\_validate\_name PASSED                                                                                                   \[ 83%]

test\_day33\_boundary\_and\_invalid\_cases.py::test\_check\_duplicate\_id PASSED                                                                                              \[100%]



============================================================================ 6 passed in 0.08s =============================================================================

PS C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects>



**Day 35**

**Practice Without Copying:**

Problem-solving ability grows when you attempt a problem before asking for help.



**knowledge check:**

1\. What did you try before asking for help?

&#x20;  I tried normalising the study topics to lowercase and using a dictionary to count how many times each topic appeared. I also used enumerate() to track each item and print the running count.

2\. Which part of the solution is your own reasoning?

&#x20;  My own reasoning was to convert all topics to lowercase so that “Python” and “python” would be counted as the same topic. I used a dictionary and get() to increase the count for each topic. I also used enumerate() to display the item number and current count.



My solution:

study\_topics = \['AI engineering', 'python', 'Python', 'AI engineering', 'python', 'Python', 'AI engineering', 'python', 'Python']



normalised\_topics = \[topic.lower() for topic in study\_topics]



topic\_counts = {}



for itemised, topic in enumerate(normalised\_topics):

&#x20;   topic\_counts\[topic] = topic\_counts.get(topic, 0) + 1

&#x20;   print(f"Item {itemised + 1}: '{topic}' has been counted. Current counts: {topic\_counts}")



Test case:

\- Input: The list of nine study topics.

\- Expected result: {'ai engineering': 3, 'python': 6}

\- Result: The code counts each topic correctly, ignoring differences in letter case.

My approach was to normalise the topics first, then count each occurrence using a dictionary. This helped me understand how dictionaries can store topics as keys and their frequencies as values.



why dictionary instead of set: "A set is a collection of unique elements, which means it cannot store duplicate values. If I use a set to count occurrences, it will only keep one instance of each topic, losing the information about how many times each topic appears. A dictionary, on the other hand, gives me the ability to map each unique topic to its count, enabling me to retain the frequency of each topic in the list".



**Day 36**

**Checkpoint: Independent Coding Challenge**

**Knowledge check:**

1\. What rules must be written before coding?

I decided that zero and positive study minutes are valid, while negative values should be ignored. The function should calculate total minutes, count valid sessions, and identify the longest session. For an empty list, all three results should be zero.



2\. How would you prove your solution handles an empty list?

I would test the function with an empty list \[] and confirm that it returns total minutes as 0, valid sessions as 0, and longest session as 0.

Before writing my code, I defined a valid session as a non negative number (0 or greater, excluding booleans), while invalid entries like negative numbers or non-numbers are skipped. For \[20, 0, 35], total minutes is 55, valid sessions is 3, and the longest session is 35. When the list is empty or has no valid entries, total minutes and valid sessions are 0, and the longest session is None so it isn't confused with a real zero minute session. I tested normal inputs, a zero-minute session, negative/invalid entries, and an empty list to verify each edge case.



**Day 37**

**Understanding AI and Generative AI**

**Practise: Comparing Rule-Based Software, Machine Learning and Generative AI**

1\. Rule-Based Software

Rule-based software follows fixed instructions written by a programmer. For example, a study tracker marks a session as completed when a learner reaches 60 study minutes. It does not learn from data; it simply follows the programmed rule.



2\. Machine Learning (ML)

Machine learning uses data to identify patterns and make predictions or decisions. For example, a system can analyse a learner's previous study records to predict whether they are likely to meet their weekly study target.



3\. Generative AI

Generative AI produces new content such as text, images, or code in response to prompts. For example, ChatGPT can generate a personalised Python explanation or create a coding example based on a learner's request.



**Knowledge Check:**

1\. Which example follows fixed rules?

The rule-based study tracker follows fixed rules because the programmer explicitly instructs it to mark a session as completed when study minutes reach 60.



2\. Why should the generated explanation still be checked?

The generated explanation should still be checked because AI can produce inaccurate information, misleading statements, or errors even when its response sounds convincing. Verifying the information helps ensure that it is accurate and reliable.



I learned that rule-based software follows fixed instructions, machine learning learns patterns from data, and generative AI creates new content in response to prompts. I used a study tracker, a study performance prediction system, and ChatGPT as examples to explain the differences. I also understand that AI-generated answers should be verified because they may contain inaccurate information.



**Day 38: Anatomy of a Good Prompt**

**Practise: Rewriting Three Vague Questions into Specific Tutor Prompts**



1\. Vague question: Explain Python functions.



Improved prompt:



I am a Python beginner who understands variables and basic conditional statements but struggles with functions. Teach me what a function is using a simple everyday example. Explain the concept step by step, show a small Python example, and explain each line in beginner-friendly language. Give me one practice exercise without providing the solution immediately.



2\. Vague question: Teach me Python loops.



Improved prompt:



I am a Python beginner learning lists and loops. Explain how a for loop works using a list of study session minutes as an example. Start with the concept before showing code. Keep the example simple, explain each line, and give me two practice questions to test my understanding.



3\. Vague question: Help me fix my Python code.



Improved prompt:



I am a beginner learning Python in VS Code. I will provide my code and the error message. Help me identify the error, explain why it happens, and guide me toward correcting it. Keep my original coding approach where possible. Do not rewrite the entire program or give me an advanced solution unless necessary. Explain the correction step by step.

**Knowledge Check:**

1\. Which parts of the second prompt describe background knowledge and desired format?

The background knowledge is that I am a Python beginner learning lists and loops. The desired format is to explain the concept first, use a simple study session example, explain each line, and provide two practice questions.



2\. What is one useful constraint?

One useful constraint is to ask the AI not to provide the complete solution immediately, so I can attempt the exercise independently and strengthen my understanding.



I rewrote three vague questions into clear and specific prompts for a Python beginner. Each prompt provides background knowledge, identifies the learning goal, requests a manageable example, and specifies how the explanation should be delivered. I also included constraints such as avoiding advanced solutions and allowing me to practise independently before seeing the solution.



**Day 39**

**AI as a Socratic Tutor:**



Practise: Learning Python For Loops Through Questions

Hint 1: If you have a list of study minutes \[20, 30, 40], how can you access each number one after another?

My Answer: I can use a for loop to go through the list and pick each number one at a time.



Hint 2: If I want to add all the study minutes together, what should I do before starting the loop?

My Answer: I should create a variable called total\_minutes and set it to zero so I can keep adding the numbers to it.



Hint 3: How can I add each number to the total as the loop runs?

My Answer: I can use total\_minutes = total\_minutes + minutes to add each number to the previous total until the loop finishes.



My Independent Python Solution:

study\_minutes = {

&#x20;   'first\_session': 20,

&#x20;   'second\_session': 30,

&#x20;   'third\_session': 40

}



total\_minutes = 0



for identifier, minutes in study\_minutes.items():

\#for identifier, minutes in enumerate(study\_minutes.values()):

&#x20;   total\_minutes = total\_minutes + minutes

&#x20;   print(f'{identifier}:--> {minutes} minutes')



print(f'Total study minutes: {total\_minutes}')

Expected output:



first\_session:--> 20 minutes

second\_session:--> 30 minutes

third\_session:--> 40 minutes

Total study minutes: 90





Knowledge Check

1\. How can a hint be helpful without solving the task for you?

A hint helps me understand what to do next without giving me the full answer. It encourages me to think for myself, understand the problem, and try to find the solution independently.



2\. What would you do if the AI immediately gives full code?

I would ask the AI to guide me step by step using simple questions and hints instead of giving me the full code immediately. This would help me understand the logic and improve my coding skills.



I used AI as a tutor to learn how for loops work through questions and hints rather than receiving the solution immediately. I learned how to access items in a list, initialise a variable, and add values to a running total. I then wrote a simple Python program to calculate the total study minutes and got an expected result of 90.



**Day 40: AI for Debugging**

**Practise: Identifying and Fixing a Python Bug:**

1\. My original code (Before fixing)

def count\_positive\_durations(durations):

&#x20;   count = 0



&#x20;   for minutes in durations:

&#x20;       if minutes:

&#x20;           count += 1



&#x20;   return count





study\_minutes = \[0, 10, 20,50,101,30, 0, 60, 70, 0, 90, 100]



print(count\_positive\_durations(study\_minutes))



'''

What I asked AI



My Python code should count zero as a valid study duration, but it only counts positive values. I used if minutes: to check the values. Please identify the possible cause of the error and give me a hint to correct it without rewriting my entire code.



My corrected code (After fixing)

'''

def count\_positive\_durations(durations):

&#x20;   count = 0



&#x20;   for minutes in durations:

&#x20;       if minutes >= 0:  # Changed the condition to include zero

&#x20;           count += 1



&#x20;   return count



study\_minutes = \[0, 10, 20, 50, 101, 30, 0, 60, 70, 0, 90, 100]

print(count\_positive\_durations(study\_minutes))



Knowledge Check

1\. What input reproduces the problem?

The input \[0, 10, 20, 50, 101, 30, 0, 60, 70, 0, 90, 100] reproduces the problem because the original code skips zero and counts the rest as a valid session.



2\. Why is a small snippet easier to debug than an entire project?

A small code snippet makes it easier to focus on the specific problem, understand the expected and actual results, and identify the possible cause without being distracted by unrelated parts of the program.

I presented a small Python function that was expected to count zero as a valid study duration but returned an incorrect count. I identified that if minutes: skips zero because zero is treated as false in Python. I corrected the condition to if minutes >= 0: and verified that the expected result for \[0, 10] is two valid sessions.



**Day 41**

**AI-Assisted Test Design:**

**Knowledge Check**

1\. Why is an AI-generated expected result not automatically authoritative?

AI can hallucinate and make mistakes or misunderstand the requirements. I must check its suggestions against my own rules and run the tests to confirm the results.



2\. Which rule should decide whether L01 and l01 are the same ID?

.lower() rule. The program requirements should decide whether IDs are case sensitive. If they are case sensitive, L01 and l01 are different IDs.

My predictions and the AI suggestions matched the expected results of my function. The tests showed that valid IDs are accepted, while empty and spaces only IDs are rejected. I also confirmed that the function accepts lowercase IDs and IDs containing extra spaces because it uses .lower() and .strip().

|TEST|INPUT|MY PREDICTION|AI SUGGESTION|ACTUAL RESULT|
|-|-|-|-|-|
|Case 1|"L01"|Valid(True)|Valid(True)|Valid(True)|
|Case 2|""|Invalid(False)|Invalid(False)|Invalid(False)|
|Case 3|"    "|Invalid(False)|Invalid(False)|Invalid(False)|
|Case 4|"L02"|Valid(True)|Valid(True)|Valid(True)|
|Case 5|" L01  "|Valid(True)|Valid after removing spaces|Valid(True)|
|Case 6|"l01"|Valid|Valid|Valid(True)|



Day 42

Checkpoint:

Responsible AI Assessment



1: Functions

&#x20;What is the purpose of a Python function?

A function is a reusable block of code that performs a specific task. It helps us organise our code and avoid repeating the same instructions.



Example:

**def add\_numbers(a, b):**

&#x20;   **return a + b**



**print(add\_numbers(5, 3))**



output: 8



2: **Loops**

**numbers = \[10, 20, 30]**

**total = 0**



**for number in numbers:**

&#x20;   **total = total + number**



**print(total)**

&#x20;What will this code print, and why?

it will print 60, because the loop goes through each number in the list and adds it to total.



3: Dictionaries

&#x20;What does .items() allow you to access when looping through a dictionary?

&#x20;.items() method allows us to access both the key and its corresponding value in a dictionary.



Example:

**study\_minutes = {**

&#x20;   **"Python": 30,**

&#x20;   **"AI": 20**

**}**



**for subject, minutes in study\_minutes.items():**

&#x20;   **print(f"{subject}: {minutes}")**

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

&#x20;AI-generated code may contain errors, incorrect logic or misunderstand the requirements. Testing helps confirm that the code produces the expected result and works according to the task instructions.



**Knowledge Check**

1\. What did you verify for yourself?

I verified the Python examples by checking how functions, loops and dictionaries work. I also checked the calculations and expected outputs to make sure they were correct. I learned not to depend entirely on AI answers without testing or understanding them myself.



2\. Which information should never be pasted into a public AI chat?

Personal records, passwords, PINs, bank details, confidential workplace documents, private customer information, sensitive business information and another person's private work should never be pasted into a public AI chat without proper authorisation and protection.



Knowledge Check

1\. What does cd change?

cd changes the current working directory in the terminal. It allows me to move from one folder to another.



2\. How can you confirm you are in the folder containing your script?

I can use pwd to check my current directory and ls to list its contents. If my Python script appears in the list, I can confirm that I am in the correct folder.



**Day44**

**GIT TRACKS:**



**Knowledge Check**

1\. What is the difference between staging and committing?

Staging means selecting the changes I want to include in the next commit using git add. Committing means saving those staged changes as a snapshot in the Git repository using git commit.



2\. Why should a commit message describe the change?

A descriptive commit message helps me and other developers understand what was changed without having to inspect every file. It makes the project history easier to read, track and maintain.



I initialised a Git repository in my practice folder using git init.



I inspected the repository using git status to understand which files Git was tracking and which were still untracked.



I staged my Python script, study.py, using git add study.py and created a commit with the descriptive message:



Add initial Python study script



I verified the commit using git log -1 --oneline.



This exercise helped me understand the difference between staging changes and committing them. I also learned that descriptive commit messages make it easier to understand project history and track development progress.



**Day 45**

**Branches and Small Changes:**

A branch lets you work on a change separately. Smaller commits are easier to review and undo.

**Knowledge Check**

1. What problem does branching solve?

Branching allows me to work on a new feature or improvement without making direct changes to the main branch. It helps me experiment, test and develop changes safely before deciding whether to merge them.
2. How would you describe the feature in a review request?
I added a calculate\_total() function that accepts a list of study session minutes, calculates the total using a loop and returns the result. I tested the function with sample study data and confirmed that it produces the expected total of 90 minutes.





**Day 46
Documenting a Project:**
A README tells another developer what a project does and how to run or test it.
it is a practical guide for the next person who opens your project. The most important sections are what it does, how to set it up, how to run it and what to expect. Specific instructions beat lengthy descriptions.

**Knowledge Check:**

1\. What is the minimum information a stranger needs to run your work?

A stranger needs to know the purpose of the program, the required Python version, the filename, how to run it, what input to provide and what output to expect.



2\. Why include an example result?

An example result helps users understand how the program should behave. It also allows them to compare their own output with the expected result and identify possible errors.



**Day 47**

**Giving Useful Feedback**

Effective code review focuses on a specific behaviour and a reproducible example, not the author's character.

it is a conversation about behaviour, clarity and assumptions of a program. Useful feedback includes a concrete example and a constructive suggestion. It is not a judgement of the person's intelligence or effort.

**Knowledge Check:**

1\. What evidence makes feedback useful?

Useful feedback is supported by specific examples, test results or observed behaviour. It explains what happened, why it matters and how the code could be improved.



2\. How can you respond respectfully when you disagree with a reviewer?

I would explain my thoughts calmly, provide evidence from my code or test results, and ask the reviewer to clarify their concern. I would remain open to suggestions and focus on improving the program rather than arguing.



I performed a self review of my Python running total program.

My first observation was that the program correctly ignores negative values and prevents them from affecting the running total. I confirmed this by checking how the value -4 was handled.



My second observation was that the program uses `enumerate()` and a formatted table to display each step clearly. This makes it easier to understand and verify the calculation.



I am improving my program by placing the calculation inside a reusable function called calculate\_total(). This would make the code easier to test and use with different lists.

&#x20;constructive feedback indeed should be specific, supported by evidence and focused on practical improvements.

A good code review helps identify what works well, what can be improved and how to make code clearer and more reliable.





**Day 48**

**Checkpoint:**

**Collaboration Exercise**

Collaboration combines clear ownership, communication, tests and a reviewable result. It effectively means agreeing on the goal, defining interfaces, documenting what changed and checking that pieces still work together. Even a solo learner can practise these habits through a written plan and self review.



My Plan

I worked independently on improving my Python study-session analyzer.

\- Developer: Write and improve the function.

\- Tester: Test different inputs and verify the results.

\- Reviewer: Check the code and identify possible improvements.

As a solo writer I performed all the task roles myself.



&#x20;my code before improvement:

values = \[10, 15, -4, 20]

total = 0



print("Step | Value | Action          | Total")

print("-----|-------|-----------------|------")

print(f"{0:^4} | {'-':^5} | {'start':^15} | {total:^5}")



for step, value in enumerate(values, start=1):

&#x20;   if value < 0:

&#x20;       action = "ignored negative"

&#x20;   else:

&#x20;       total += value

&#x20;       action = "added"



&#x20;   print(f"{step:^4} | {value:^5} | {action:^15} | {total:^5}")



**Improved version with a function:**



def calculate\_total(values):

&#x20;   total = 0

&#x20;   print("Step | Value | Action          | Total")

&#x20;   print("-----|-------|-----------------|------")

&#x20;   print(f"{0:^4} | {'-':^5} | {'start':^15} | {total:^5}")



&#x20;   for step, value in enumerate(values, start=1):

&#x20;       if value < 0:

&#x20;           action = "ignored negative"

&#x20;       else:

&#x20;           total += value

&#x20;           action = "added"



&#x20;       print(f"{step:^4} | {value:^5} | {action:^15} | {total:^5}")

&#x20;   return total

\# Example usage

values = \[10, 15, -4, 20]

total = calculate\_total(values)

print(f"Final total: {total}")



Review Notes:

&#x20;1: The program correctly ignores negative values without changing the running total.



&#x20;2: The table clearly displays each step, the value processed, the action taken and the running total.



I improved and added a reusable calculate\_total() function and a return total statement so the final result can be reused with different lists.



**Knowledge Check:**

1\. Why agree on a data format first?

when we work in peers, it is necessary to agree on data format to enable and ensure everyone uses the same structure and field names, reduce confusion and prevent integration errors.



2\. What should happen if a teammate is temporarily unavailable?

The team should communicate the delay, document the progress, review task ownership and arrange support or temporary reassignment if necessary.



**Module 9**

**Days 49 to 54**

**Files, Persistence and Project Design**



**Day 49**

**Reading and Writing Text Files:**

Information in variables disappears when a program ends. Files allow information to persist.

Programs normally lose in memory variables when they stop. A text file persists information on disk so a later run can access it. Opening a file with a context manager helps close it reliably after reading or writing.



**Knowledge Check:**

1\. What remains after the program exits?

The information saved in the text file remains on disk, even after the program stops. Variables stored only in memory are normally lost.



2\. When might write mode accidentally erase data?

Write mode "w" can erase existing file content when the file is opened. If I want to preserve existing content and add new information, I can use append mode "a".



**Day 50**

**Representing Data with JSON:**

JSON is a text format for storing objects and lists that Python can map to dictionaries and lists. it represents lists, dictionaries, strings, numbers and booleans in a portable text format. Python's json module can save and load these structures. Data should contain only fields needed by the application.



**Knowledge check:**

1\. Why is JSON useful for a small project?

JSON helps store and share data in a format that other programs can understand.



2\. How is a JSON file different from a live Python variable?

A Python variable exists while the program is running, while a JSON file saves data so it can be loaded again after the program closes.



**Day 51**

**Safe Data Loading and Saving:**

File operations can fail. Missing files, malformed JSON and accidental overwrites deserve deliberate handling. A missing file is not the same as a damaged file. On a first run, missing data may reasonably mean 'start empty'; malformed JSON may require stopping safely so no data is lost. Never silently overwrite a file you cannot read.

**Knowledge check:**

1\. Why should these two errors be handled differently?

A missing file can start with an empty list, but damaged JSON may contain important data that should be protected.



2\. How can you demonstrate that damaged data was preserved?

Make the JSON file invalid, run the program, and check that the error message appears without overwriting the file.

I created load\_data() and save\_data() functions to handle JSON files. If the file is missing, the program starts with an empty list. If the JSON file is damaged, it displays an error and returns None without overwriting the file. This helps protect saved data.



**Day 52**

**Validating Records:**

Data checks protect the logic of a program. Validate non empty names, positive targets and non negative minutes before saving. Validation protects the rules of a project. It should happen before saving and must use consistent requirements. Define the shape of a valid record before writing the validation function.



**Knowledge check:**

Which fields are missing from the bad example?

The topic and date fields are missing. The learner ID is present, but the minutes are negative.



Why should validation happen before file writing?

Record Validation helps maintain reliable records and prevents incorrect or incomplete data from being saved.



**Day 53**

**Summaries and Progress Report:**

A report turns raw records into useful information. Compute totals from the source records rather than entering them manually.



Knowledge check

What could cause division by zero?

A target of zero would cause division by zero. That is why we check the target first. 

&#x20;'if target <= 0:

&#x20;       return "Invalid target: Target must be a positive integer." '



2\. Why should totals be calculated from saved sessions each time?

To ensure the report uses actual session records instead of manually entered totals.

I created a calculate\_progress() function to calculate total study minutes and progress percentages. I tested three fictional learners, including one with no study sessions. The program correctly returned zero minutes for that learner and calculated progress for the others.



**Day 54**

**Milestone**

**Project Brief: Plan StudyCircle:**

A project plan becomes manageable when you know its users, rules, data, features and tests. Before beginning a project, define the user, problem, minimum features, data fields, invalid cases and success tests. A one-page plan prevents spending all your effort on a menu while ignoring correctness.



&#x20;StudyCircle Project Specification





StudyCircle is a simple Python application that helps learners record study sessions, set learning goals and monitor their learning progress.



&#x20;**Menu Options**

The program will have six main menu options:



\- Add learner.

\- Set learning goal.

\- Record study session.

\- View learner progress.

\- View group summary.

\- Exit program.



&#x20;**Sample Records**



Learner Record

```python

{"id": "L01", "name": "Ada", "target": 100}

```



Session Record

```python

{

&#x20;   "learner\_id": "L01",

&#x20;   "topic": "Python",

&#x20;   "date": "2026-12-14",

&#x20;   "minutes": 30

}

```



&#x20;**Persistence Approach**



I intend to use Python's JSON module to save and retrieve learner records and study sessions.

\- `learners.json` will store learner information.

\- `sessions.json` will store study session information.

This will ensure that saved information remains available after the program closes and restarts.



&#x20;**Acceptance Tests**

\- Adding a learner with valid details should save the learner successfully.

\- Adding a learner with an existing ID should display an error.

\- Entering a zero or negative learning target should be rejected.

\- Recording a session with negative minutes should be rejected.

\- Recording a session for an unknown learner should be rejected.

\- Viewing progress should display the correct total study minutes and percentage.

\- A learner without study sessions should have zero study minutes.

\- Restarting the program should retain previously saved records.



&#x20;**Validation Rules**

\- Learner IDs must be unique.

\- Names and topics must not be empty.

\- Learning targets must be positive integers.

\- Study minutes must be non-negative integers.

\- Dates must follow YYYY-MM-DD format.

\- Every session must belong to a registered learner.



The project will be considered successful when users can add learners, set goals, record sessions, view individual progress and group summaries, and retrieve saved records after restarting the program.

I did the review of this plan based on my current understanding of Python, functions, dictionaries, JSON storage and data validation.



**Knowledge check:**

Which features are necessary for the first working version?

Adding learners, setting goals, recording sessions, viewing progress, group summaries and saving records.



What is one attractive feature that should be postponed?

A mobile application, because the priority is to complete and test the basic Python application first.



**Day 55**

**Set Up the Application:**

Start with a working skeleton before adding features. A clear menu and data model are enough for the first version.

A project skeleton should run before it is feature-complete. A minimal menu, a main entry point and a clear data model let you add one working feature at a time. Early successful runs reduce debugging complexity.



**Knowledge check:**

Why is a running skeleton useful?

It gives room for and allows me initiate and establish a working foundation for my program. I can then add and test each feature one at a time without building the entire application at once.



What happens if the user enters an unknown menu choice?

The program displays an error message and redirect or returns users to the menu because the while loop continues.



**program`s output:**

===== STUDYCIRCLE =====

1\. Add Learner

2\. Set Goal

3\. Record Session

4\. View Progress

5\. Exit

Enter your choice (1-5): 4

View Progress: Feature under construction.



===== STUDYCIRCLE =====

1\. Add Learner

2\. Set Goal

3\. Record Session

4\. View Progress

5\. Exit

Enter your choice (1-5): 5

Thank you for using StudyCircle. Goodbye!

PS C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects> 





**Day 56**

**Learners and Goals:**

Each learner needs a unique identifier. Goals should belong to an existing learner and include a positive target. Learners should have stable, unique IDs because names may repeat. A goal belongs to an existing learner, and a target must be a sensible positive number. Check each rule before changing stored data.



**Knowledge check**:

Why are IDs safer than names?

IDs are safer because each learner has a unique identifier. Two learners can have the same name, but their IDs help the programme identify the correct learner and prevent confusion.



What part of your code guarantees that duplicates do not appear?

The learner (For) loop 

&#x09;for learner in learners:

&#x20;   if learner\["id"] == learner\_id:

&#x20;       return "Error: Learner ID already exists."

The above confirms whether learner`s ID exist or not before adding the learner with the ID



**Day 57**

**Sessions and Calculations:**

A session records a learner, topic, date and minutes. Progress totals should be calculated from the session records. Recording a session requires valid data and a known learner. A total is calculated by adding the minutes from relevant sessions; this is a small example of separating data storage from business logic.



**Knowledge check:**

What happens when a learner has no sessions?

The program returns zero because total\_minutes starts at zero and no session is available to add to it.



How do you ensure rejected input cannot affect the report?

We perform the validation checks before adding a session to the sessions list.



**Program output:**

&#x09;PS C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects> \& "C:/Program Files/Python315/python.exe" c:/Users/User/Desktop/practice/Learn2earn\_projects/day57\_sessions\_and\_calculations.py

Learner added successfully.

Learner added successfully.

Learning goal saved successfully.

Learning goal saved successfully.

Session recorded successfully.

Session recorded successfully.

Error: Learner ID not found.

Error: Minutes cannot be negative.

Error: Learner ID cannot be empty.



===== STUDYCIRCLE PROGRESS =====



Learner: Ada

Total study minutes: 60



Learner: Ben

Total study minutes: 0

PS C:\\Users\\User\\Desktop\\practice\\Learn2earn\_projects> 



**Day 58**

**Make StudyCircle Remember:**

Persist valid records so a user can close the application and continue later. Persistence means the application's important records survive a restart. Loading should happen at startup, saving when the data changes or before a clearly labelled exit. we must also protect data when a file cannot be parsed.



**Knowledge check:**

How will you prove that a restart preserves data?

I will add fictional learners, goals and sessions, exit the application, run it again and check whether the same records and calculated totals are still available.



What should happen when saving fails?

The application should display a readable error message, avoid treating the record as successfully saved and preserve the existing file as much as possible. In our implementation, we also remove the unsaved record from the in-memory list.



**Day 59**

**Test, Review and Document:**

A complete app needs tests and documentation, not only features. it is also necessary to let or invite another person to try unexpected inputs. Documentation and tests turn a working prototype into a handover-ready project. Think like a first-time user: can they install it, choose a command, recover from invalid input and understand the limits?



**Project: StudyCircle Learning Progress Tracker**



&#x20;1. Acceptance Tests



I prepared eight acceptance tests to check whether StudyCircle works correctly.



Test 1: Add a valid learner.

Expected result: The learner is added successfully.

Actual result: Passed



Test 2: Add a learner with a blank name.

Expected result: An error message is displayed.

Actual result: Failed



Test 3: Add a learner with an existing ID.

Expected result: The application rejects the duplicate ID.

Actual result: Failed



Test 4: Set a goal with zero minutes.

Expected result: The application rejects the invalid target.

Actual result: Failed



Test 5: Record a session for an unknown learner.

Expected result: An error message is displayed.

Actual result: Failed



Test 6: Record a session with negative minutes.

Expected result: The application rejects the invalid session.

Actual result: Failed



Test 7: View progress for a learner without sessions.

Expected result: The total study time is zero minutes.

Actual result: Passed



Test 8: Restart the application after saving records.

Expected result: Previously saved records are loaded successfully.

Actual result: Passed



&#x20;2. Important Failure Fixed



I identified a problem with JSON data storage. I had used append mode ("a") when saving complete JSON lists. This caused multiple JSON lists to be joined together, making the file invalid.



I fixed the problem by changing the file-writing mode back to "w". I also corrected the affected JSON file so that it contained one valid list of records.



I checked the JSON structure and restarted the application to confirm that the saved records could be loaded.



&#x20;**Knowledge Check:**

What did an unfamiliar user find confusing?

An unfamiliar user might find it confusing to know that a learner must be added before setting a learning goal or recording a study session. Clear instructions and error messages would make the application easier to use.



Which failing test did you fix, and how did you verify the fix?

I fixed the JSON data storage test. The problem occurred because append mode ("a") added a new complete JSON list to the existing list, causing invalid JSON. I changed the saving mode to "w", corrected the JSON file, and checked that the application could load the saved records after restarting.



&#x20;Documentation and Sample Dataset

I used the previous README file I prepared for Day58 to explaining the project's purpose, features, Python requirements, and instructions for running the application and also prepared sample JSON datasets for learners, goals, and sessions to demonstrate how StudyCircle stores learning information.



&#x20;AI-Use Disclosure

I used AI assistance for explanations, debugging, code review and afterward, I reviewed the suggestions and used them to improve my understanding of Python, JSON storage, input validation, and testing.





**Day 60**

**Milestone**

**Final Demonstration and Readiness Check:**



**Knowledge Check:**

&#x20;Can you explain the application's data flow without reading every line?

Yes. StudyCircle loads existing records from JSON files when it starts. Users can add learners, set learning goals, and record study sessions. The application validates the information, updates the relevant records, and saves the changes to the JSON files. It then uses the saved information to calculate and display learning progress.



&#x20;What evidence shows it is ready for another learner to try?

StudyCircle has its main features, input validation, progress calculations, and JSON data storage. I have also prepared acceptance test cases, project documentation, a README, and sample datasets. These provide instructions and checks that another learner can use to try the application and give feedback.





**Honest Learning Reflection:**

1\. Most challenging topic

The most challenging part was keeping input validation, data persistence, and progress calculations properly organised. I learned that invalid data should be rejected before it enters the saved records and that progress totals must remain accurate even after restarting the application.



2\. What went wrong in a test and how I found it

I encountered a JSON storage problem when I used append mode (`"a"`) instead of write mode (`"w"`). This caused multiple JSON lists to be joined together, making the file invalid. I discovered the problem while checking the saved data and corrected it by changing the file-writing mode and repairing the affected JSON file.



3\. How feedback and review changed my program

Reviewing my code and testing different situations helped me understand the importance of checking inputs before updating or saving records. It also encouraged me to improve error handling, organise my functions more clearly, and provide better instructions in my README file.



4\. Strongest growth and next skill

My strongest growth is understanding how small, focused functions and proper validation make a program easier to understand, debug, and maintain. My next goal is to practise writing more automated tests and handling additional edge cases as I continue developing my Python programming skills.



