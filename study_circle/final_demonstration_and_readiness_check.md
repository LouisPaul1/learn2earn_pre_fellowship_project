# StudyCircle Learning Progress Tracker

## Final Demonstration and Readiness Check

**Training Days:** Day 59 and Day 60  
**Project:** StudyCircle Learning Progress Tracker  
**Language:** Python  
**Data Storage:** JSON  
**Project Type:** Command-Line Application

---

## DAY 59: TEST, REVIEW AND DOCUMENT

## 1. Project Overview

StudyCircle is a beginner-friendly Python application designed to help learners manage their learning goals, record study sessions, and monitor their learning progress.

The application uses JSON files to store learner information, learning goals, and study sessions so that records can remain available after the program closes.

## 2. Acceptance Tests

I prepared eight acceptance tests to check the main features and behaviour of StudyCircle.

**Test 1: Add a valid learner**
Expected result: The learner is added successfully.
Actual result: Passed

**Test 2: Add a learner with a blank or empty name**
Expected result: An error message is displayed.
Actual result: Failed

**Test 3: Add a learner with an existing ID**
Expected result: The application rejects the duplicate learner ID.
Actual result: Failed

**Test 4: Set a goal with zero minutes**
Expected result: The application rejects the invalid target.
Actual result: failed(Target must be a positive integer)

**Test 5: Record a session for an unknown learner**
Expected result: An error message is displayed.
Actual result: Failed(learner does not exist)

**Test 6: Record a session with negative minutes**
Expected result: The application rejects the invalid session.
Actual result: Failed( Minutes cannot be negative.)

**Test 7: View progress for a learner without sessions**
Expected result: The total study time is zero minutes.
Actual result: Passed( Learner: Peter
Total study minutes: 100
Study target: 100
Progress: 100.0 %

Learner: Ada
Total study minutes: 0.)

**Test 8: Restart the application after saving records**
Expected result: Previously saved records are loaded successfully.
Actual result: Passed

## 3. Important Bug Identified and Fixed

I identified a problem with JSON data storage when I used append mode ("a") instead of write mode ("w") to save complete JSON lists.

This caused multiple JSON lists to be joined together, making the file invalid.

I corrected the problem by changing the file-writing mode back to "w". I also repaired the affected JSON file so that it contained one valid list of records.

This helped me understand why the correct file-writing mode is important when working with JSON data.

## 5. Documentation and Sample Dataset

I prepared project documentation explaining the purpose of StudyCircle, its main features, Python requirements, and instructions for running the application in my README.md file
I also prepared sample JSON datasets for learners, goals, and sessions to demonstrate how the application stores learning information.

## 6. AI-Use Disclosure

I used AI assistance for explanations, debugging, code review, and documentation. I reviewed the suggestions and used them to improve my understanding of Python programming, JSON storage, input validation, and testing.

## 7. Review Note

This exercise taught me that a complete application needs more than working features. It also needs testing, clear documentation, proper error handling, and reliable data storage.

I improved StudyCircle by identifying and correcting a JSON storage problem. I also learned the importance of testing invalid inputs and considering the experience of someone using the application for the first time.

---

## DAY 60: FINAL DEMONSTRATION AND READINESS CHECK

## 1. Brief StudyCircle Demonstration

I demonstrated the main features of my StudyCircle application using a sample learner named Ada.

The demonstration followed these steps:

1. I started the StudyCircle application.
2. I added Ada with learner ID L03.
3. I set Ada's learning goal to 120 minutes.
4. I recorded a study session of 30 minutes.
5. I viewed Ada's progress report.
6. The application calculated her total study time as 30 minutes and her progress as 25%.
7. I exited the application and reopened it to check whether the saved records were still available.

## 2. Design Decision

I used JSON files to store learners, goals, and study sessions. I chose JSON because it provides a simple way to save and retrieve information without setting up a database. I also separated the application into functions for adding learners, setting goals, recording sessions, calculating progress, and saving data. This makes the code easier to understand, test, and maintain.

## 4. Current Project Limitations

StudyCircle is still a beginner-level command-line application.

It does not yet have:

- A graphical user interface.
- Online database storage.
- User login and authentication.
- Cloud backup or synchronisation.
- Automatic notifications or reminders.

## 5. Future Improvements

I would like to improve StudyCircle by:

- Adding a simple graphical user interface.
- Introducing database management.
- Improving data security and backup.
- Supporting multiple learners.
- Adding progress charts and learning reminders.

## 6. Learning Reflection

Working on StudyCircle has improved my understanding of Python programming, functions, loops, dictionaries, lists, input validation, file handling, JSON storage, debugging, and testing.

I have learned that developing an application requires more than writing code. It also involves planning, testing, documentation, problem-solving, and continuous improvement.

One important lesson I learned is that I should understand how my code works instead of simply making it run. I am becoming more confident in identifying errors, explaining my decisions, and improving my project step by step.

## 7. Final Project Status

StudyCircle has developed from a basic Python program into a structured learning progress tracker prototype.

The project includes its main application features, JSON data storage, input validation, acceptance test cases, documentation, sample datasets, and an AI-use disclosure.

I consider StudyCircle a foundation for further development and will continue improving it as I advance in Python programming and software development.

---

## HOW TO RUN STUDYCIRCLE

1. Install Python.
2. Open the `study_circle` folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

   `python main_improved.py`

5. Follow the menu instructions to add learners, set goals, record sessions, view progress, and view group summaries.

**Final Note:** Test the application before demonstrating it. Record actual test results, correct any remaining failures, and be honest about features that are not yet implemented.
