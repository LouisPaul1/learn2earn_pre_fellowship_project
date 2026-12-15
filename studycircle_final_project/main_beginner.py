

"""
StudyCircle - Learning Progress Tracker

A beginner-friendly Python command-line project.

Features:
- Add learners
- Set or update learning goals
- Record study sessions
- View individual progress
- View group summary
- Save records in JSON files
"""

import json
import os
from datetime import datetime


# Get the folder where this Python program is saved.
# This helps the program find its JSON files.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

LEARNERS_FILE = os.path.join(BASE_DIR, "learners.json")
GOALS_FILE = os.path.join(BASE_DIR, "goals.json")
SESSIONS_FILE = os.path.join(BASE_DIR, "sessions.json")


# Load information from a JSON file.
def load_data(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Each data file must contain a list.
        if type(data) != list:
            print("Error: File must contain a JSON list.")
            return None

        return data

    except FileNotFoundError:
        # If the file does not exist, start with an empty list.
        return []

    except json.JSONDecodeError:
        print("Error: JSON file contains invalid data.")
        return None

    except OSError as error:
        print("Error reading file:", error)
        return None


# Save information to a JSON file.
def save_data(data, filename):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        return True

    except (OSError, TypeError) as error:
        print("Error saving file:", error)
        return False


# Load saved records when the program starts.
learners = load_data(LEARNERS_FILE)
goals = load_data(GOALS_FILE)
sessions = load_data(SESSIONS_FILE)


# Check whether all data files loaded successfully.
def data_is_ready():
    if learners is None:
        return False

    if goals is None:
        return False

    if sessions is None:
        return False

    return True


# Find a learner using their ID.
def find_learner(learner_id):
    for learner in learners:
        if learner["id"] == learner_id:
            return learner

    return None


# Add a new learner.
def add_learner(learner_id, name):
    learner_id = learner_id.strip()
    name = name.strip()

    if learner_id == "":
        return "Error: Learner ID cannot be blank."

    if name == "":
        return "Error: Learner name cannot be blank."

    if find_learner(learner_id) is not None:
        return "Error: Learner ID already exists."

    # Create a learner record.
    learner = {
        "id": learner_id,
        "name": name
    }

    # Add the learner to the list.
    learners.append(learner)

    # Save the updated list.
    if save_data(learners, LEARNERS_FILE):
        return "Learner added successfully."

    # Remove the learner if saving failed.
    learners.pop()

    return "Learner was not added because saving failed."


# Set or update a learner's study goal.
def set_goal(learner_id, target):
    learner_id = learner_id.strip()

    if find_learner(learner_id) is None:
        return "Error: Learner ID not found."

    if type(target) != int or target <= 0:
        return "Error: Target must be a positive integer."

    # Check whether the learner already has a goal.
    for goal in goals:
        if goal["learner_id"] == learner_id:

            # Keep the old goal in case saving fails.
            old_target = goal["target"]

            # Update the goal.
            goal["target"] = target

            if save_data(goals, GOALS_FILE):
                return "Learning goal updated successfully."

            # Restore the old goal if saving failed.
            goal["target"] = old_target

            return "Goal was not saved because saving failed."

    # If no goal exists, create a new one.
    new_goal = {
        "learner_id": learner_id,
        "target": target
    }

    goals.append(new_goal)

    if save_data(goals, GOALS_FILE):
        return "Learning goal saved successfully."

    goals.pop()

    return "Goal was not saved because saving failed."


# Check whether a study session contains valid information.
def validate_session(session):

    if type(session) != dict:
        return "Error: Session must be a dictionary."

    learner_id = session.get("learner_id")

    if type(learner_id) != str or learner_id.strip() == "":
        return "Error: Learner ID is missing."

    if find_learner(learner_id) is None:
        return "Error: Learner ID was not found."

    topic = session.get("topic")

    if type(topic) != str or topic.strip() == "":
        return "Error: Study topic cannot be blank."

    date_text = session.get("date")

    if type(date_text) != str:
        return "Error: Date must use YYYY-MM-DD format."

    try:
        datetime.strptime(date_text, "%Y-%m-%d")

    except ValueError:
        return "Error: Date must use YYYY-MM-DD format."

    minutes = session.get("minutes")

    if type(minutes) != int or minutes < 0:
        return "Error: Minutes must be a non-negative integer."

    return "Validation successful."


# Record a new study session.
def record_session(learner_id, topic, date_text, minutes):

    # Remove unnecessary spaces from text inputs.
    if type(learner_id) == str:
        learner_id = learner_id.strip()

    if type(topic) == str:
        topic = topic.strip()

    if type(date_text) == str:
        date_text = date_text.strip()

    # Create a session record.
    session = {
        "learner_id": learner_id,
        "topic": topic,
        "date": date_text,
        "minutes": minutes
    }

    # Check the session before saving it.
    result = validate_session(session)

    if result != "Validation successful.":
        return result

    # Add the session to the list.
    sessions.append(session)

    if save_data(sessions, SESSIONS_FILE):
        return "Study session recorded successfully."

    # Remove the session if saving failed.
    sessions.pop()

    return "Session was not recorded because saving failed."


# Calculate the total study minutes for one learner.
def calculate_total_minutes(learner_id):

    total = 0

    for session in sessions:
        if session["learner_id"] == learner_id:
            total = total + session["minutes"]

    return total


# Calculate progress towards a study goal.
def calculate_progress(sessions_for_learner, target):

    if type(target) != int or target <= 0:
        return "Invalid target: Target must be a positive integer."

    total_minutes = 0

    # Add together all the session minutes.
    for session in sessions_for_learner:
        total_minutes = total_minutes + session["minutes"]

    # Calculate the percentage completed.
    percentage = (total_minutes / target) * 100

    return total_minutes, percentage


# Display the progress of every learner.
def show_progress():

    if len(learners) == 0:
        print("No learners have been added yet.")
        return

    print("\n===== LEARNER PROGRESS =====")

    for learner in learners:

        learner_id = learner["id"]

        print("\nLearner:", learner["name"])
        print("Learner ID:", learner_id)

        # Display the total study minutes.
        total_minutes = calculate_total_minutes(learner_id)
        print("Total study minutes:", total_minutes)

        # Find the learner's goal.
        learner_goal = None

        for goal in goals:
            if goal["learner_id"] == learner_id:
                learner_goal = goal
                break

        # Display progress if a goal exists.
        if learner_goal is None:
            print("Goal: Not set yet.")

        else:
            target = learner_goal["target"]

            learner_sessions = []

            # Collect sessions belonging to this learner.
            for session in sessions:
                if session["learner_id"] == learner_id:
                    learner_sessions.append(session)

            result = calculate_progress(learner_sessions, target)

            if type(result) == str:
                print(result)

            else:
                total, percentage = result

                print("Goal:", target, "minutes")
                print("Progress:", round(percentage, 2), "%")


# Display a summary of all learners and study sessions.
def show_group_summary():

    total_minutes = 0

    # Add the minutes from every study session.
    for session in sessions:
        total_minutes = total_minutes + session["minutes"]

    print("\n===== GROUP SUMMARY =====")
    print("Total learners:", len(learners))
    print("Total learning goals:", len(goals))
    print("Total study sessions:", len(sessions))
    print("Total group study minutes:", total_minutes)


# Display the application menu.
def show_menu():

    print("\n===== STUDYCIRCLE =====")
    print("1. Add Learner")
    print("2. Set or Update Goal")
    print("3. Record Study Session")
    print("4. View Learner Progress")
    print("5. View Group Summary")
    print("6. Exit")


# Run the application.
def main():

    while True:

        show_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":

            learner_id = input("Enter learner ID: ")
            name = input("Enter learner name: ")

            result = add_learner(learner_id, name)
            print(result)

        elif choice == "2":

            learner_id = input("Enter learner ID: ")

            try:
                target = int(input("Enter learning target in minutes: "))

                result = set_goal(learner_id, target)
                print(result)

            except ValueError:
                print("Error: Target must be a whole number.")

        elif choice == "3":

            learner_id = input("Enter learner ID: ")
            topic = input("Enter study topic: ")
            date_text = input("Enter date (YYYY-MM-DD): ")

            try:
                minutes = int(input("Enter study minutes: "))

                result = record_session(
                    learner_id,
                    topic,
                    date_text,
                    minutes
                )

                print(result)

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

            print("Invalid choice. Please select between 1 and 6.")


# Start the application only if the data files are safe to load.
if data_is_ready():
    main()

else:
    print("\nStudyCircle stopped to protect your existing data.")
    print("Please repair the damaged JSON file before restarting.")
