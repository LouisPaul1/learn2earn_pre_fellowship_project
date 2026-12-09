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

