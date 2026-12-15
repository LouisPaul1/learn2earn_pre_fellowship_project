import json
import os
from datetime import datetime

# Get the folder where this Python file is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# JSON file names
LEARNERS_FILE = os.path.join(BASE_DIR, "learners.json")
GOALS_FILE = os.path.join(BASE_DIR, "goals.json")
SESSIONS_FILE = os.path.join(BASE_DIR, "sessions.json")

# Function to load data
def load_data(filename):

    try:
        with open(filename, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        print(filename, "not found. Starting with empty records.")
        return []

    except json.JSONDecodeError:
        print("Warning:", filename, "contains damaged JSON.")
        return None

    except OSError:
        print("Error: Could not read", filename)
        return None


# Function to save data
def save_data(data, filename):

    try:
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

        return True

    except (OSError, TypeError):
        print("Error: Could not save", filename)
        return False


# Load all records when the application starts
learners = load_data(LEARNERS_FILE)
goals = load_data(GOALS_FILE)
sessions = load_data(SESSIONS_FILE)


# Function to add a learner
def add_learner(learner_id, name):

    if name.strip() == "":
        return "Error: Learner name cannot be blank."

    for learner in learners:
        if learner["id"] == learner_id:
            return "Error: Learner ID already exists."

    learner = {
        "id": learner_id,
        "name": name
    }

    learners.append(learner)

    if save_data(learners, LEARNERS_FILE):
        return "Learner added successfully."

    learners.pop()
    return "Learner was not added because saving failed."


# Function to set a learning goal
def set_goal(learner_id, target):

    for learner in learners:
        if learner["id"] == learner_id:

            if type(target) != int or target <= 0:
                return "Error: Target must be a positive integer."

            goal = {
                "learner_id": learner_id,
                "target": target
            }

            goals.append(goal)

            if save_data(goals, GOALS_FILE):
                return "Learning goal saved successfully."

            goals.pop()
            return "Goal was not saved because saving failed."

    return "Error: Learner ID not found."


# Function to record a study session
def record_session(learner_id, topic, date, minutes):

    if learner_id.strip() == "":
        return "Error: Learner ID cannot be empty."

    learner_found = False

    for learner in learners:
        if learner["id"] == learner_id:
            learner_found = True

    if not learner_found:
        return "Error: Learner ID not found."

    if topic.strip() == "":
        return "Error: Topic cannot be empty."

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return "Error: Date must use YYYY-MM-DD format."

    if type(minutes) != int or minutes < 0:
        return "Error: Minutes cannot be negative."

    session = {
        "learner_id": learner_id,
        "topic": topic,
        "date": date,
        "minutes": minutes
    }

    sessions.append(session)

    if save_data(sessions, SESSIONS_FILE):
        return "Session recorded successfully."

    sessions.pop()
    return "Session was not recorded because saving failed."


# Function to calculate total study minutes
def calculate_total_minutes(learner_id):

    total_minutes = 0

    for session in sessions:
        if session["learner_id"] == learner_id:
            total_minutes += session["minutes"]

    return total_minutes


# Function to show learner progress
def show_progress():

    for learner in learners:

        total = calculate_total_minutes(learner["id"])

        print("\nLearner:", learner["name"])
        print("Total study minutes:", total)

        for goal in goals:
            if goal["learner_id"] == learner["id"]:
                percentage = (total / goal["target"]) * 100
                print("Study target:", goal["target"])
                print("Progress:", round(percentage, 2), "%")


# Function to show group summary
def show_group_summary():

    print("\n===== GROUP SUMMARY =====")
    print("Total learners:", len(learners))
    print("Total sessions:", len(sessions))

    group_minutes = 0

    for session in sessions:
        group_minutes += session["minutes"]

    print("Total group study minutes:", group_minutes)


# Function to display the menu
def show_menu():

    print("\n===== STUDYCIRCLE =====")
    print("1. Add Learner")
    print("2. Set Goal")
    print("3. Record Session")
    print("4. View Progress")
    print("5. View Group Summary")
    print("6. Exit")


# Main application
def main():

    while True:

        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":

            learner_id = input("Enter learner ID: ").strip().lower()
            name = input("Enter learner name: ").strip().title()

            print(add_learner(learner_id, name))

        elif choice == "2":

            learner_id = input("Enter learner ID: ").strip().lower()

            try:
                target = int(input("Enter target in minutes: "))
                print(set_goal(learner_id, target))
            except ValueError:
                print("Error: Target must be a number.")

        elif choice == "3":

            learner_id = input("Enter learner ID: ").strip().lower()
            topic = input("Enter study topic: ").strip().title()
            date = input("Enter date (YYYY-MM-DD): ").strip()

            try:
                minutes = int(input("Enter study minutes: "))
                print(record_session(learner_id, topic, date, minutes))
            except ValueError:
                print("Error: Minutes must be a whole number.")

        elif choice == "4":
            show_progress()

        elif choice == "5":
            show_group_summary()

        elif choice == "6":
            print("Thank you for using StudyCircle. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


# Only start if all files loaded successfully
if learners is not None and goals is not None and sessions is not None:
    main()
else:
    print("\nStudyCircle stopped to protect your existing data.")
    print("Please repair the damaged file before restarting.")
