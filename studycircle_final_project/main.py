"""
StudyCircle - Learning Progress Tracker
A beginner-friendly command-line Python project.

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

# Store data files beside this Python file, not wherever the terminal is opened.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LEARNERS_FILE = os.path.join(BASE_DIR, "learners.json")
GOALS_FILE = os.path.join(BASE_DIR, "goals.json")
SESSIONS_FILE = os.path.join(BASE_DIR, "sessions.json")


def load_data(filename):
    """Load a JSON list. Return None if the file is damaged or unreadable."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            print(f"Warning: {os.path.basename(filename)} must contain a JSON list.")
            return None

        return data

    except FileNotFoundError:
        # A missing file is a new, empty data file.
        return []
    except json.JSONDecodeError:
        print(f"Warning: {os.path.basename(filename)} contains invalid JSON.")
        return None
    except OSError as error:
        print(f"Error reading {os.path.basename(filename)}: {error}")
        return None


def save_data(data, filename):
    """Save the complete list as valid JSON."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
            file.write("\n")
        return True
    except (OSError, TypeError) as error:
        print(f"Error saving {os.path.basename(filename)}: {error}")
        return False


# Load existing records when the program starts.
learners = load_data(LEARNERS_FILE)
goals = load_data(GOALS_FILE)
sessions = load_data(SESSIONS_FILE)


def data_is_ready():
    """Do not start if any existing data file could not be loaded safely."""
    return learners is not None and goals is not None and sessions is not None


def find_learner(learner_id):
    """Return a learner record if the ID exists, otherwise return None."""
    for learner in learners:
        if learner.get("id") == learner_id:
            return learner
    return None


def validate_session(session):
    """Return a clear error message, or 'Validation successful.'."""
    if not isinstance(session, dict):
        return "Validation failed: session must be a dictionary."

    learner_id = session.get("learner_id")
    if not isinstance(learner_id, str) or learner_id.strip() == "":
        return "Validation failed: learner ID is missing or empty."

    if find_learner(learner_id) is None:
        return "Validation failed: learner ID was not found."

    topic = session.get("topic")
    if not isinstance(topic, str) or topic.strip() == "":
        return "Validation failed: topic is missing or empty."

    date_text = session.get("date")
    if not isinstance(date_text, str):
        return "Validation failed: date must use YYYY-MM-DD format."

    try:
        datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        return "Validation failed: date must use YYYY-MM-DD format."

    minutes = session.get("minutes")
    # type(...) is used so True/False are not accepted as minute values.
    if type(minutes) is not int or minutes < 0:
        return "Validation failed: minutes must be a non-negative integer."

    return "Validation successful."


def add_learner(learner_id, name):
    """Add a learner after validating the ID and name."""
    learner_id = learner_id.strip()
    name = name.strip()

    if learner_id == "":
        return "Error: Learner ID cannot be blank."
    if name == "":
        return "Error: Learner name cannot be blank."
    if find_learner(learner_id) is not None:
        return "Error: Learner ID already exists."

    learner = {"id": learner_id, "name": name}
    learners.append(learner)

    if save_data(learners, LEARNERS_FILE):
        return "Learner added successfully."

    learners.pop()
    return "Learner was not added because saving failed."


def set_goal(learner_id, target):
    """Set a learner's target, updating their existing goal if present."""
    learner_id = learner_id.strip()

    if find_learner(learner_id) is None:
        return "Error: Learner ID not found."
    if type(target) is not int or target <= 0:
        return "Error: Target must be a positive integer."

    for goal in goals:
        if goal.get("learner_id") == learner_id:
            old_target = goal["target"]
            goal["target"] = target

            if save_data(goals, GOALS_FILE):
                return "Learning goal updated successfully."

            goal["target"] = old_target
            return "Goal was not saved because saving failed."

    new_goal = {"learner_id": learner_id, "target": target}
    goals.append(new_goal)

    if save_data(goals, GOALS_FILE):
        return "Learning goal saved successfully."

    goals.pop()
    return "Goal was not saved because saving failed."


def record_session(learner_id, topic, date_text, minutes):
    """Validate and save a study session."""
    session = {
        "learner_id": learner_id.strip() if isinstance(learner_id, str) else learner_id,
        "topic": topic.strip() if isinstance(topic, str) else topic,
        "date": date_text.strip() if isinstance(date_text, str) else date_text,
        "minutes": minutes,
    }

    result = validate_session(session)
    if result != "Validation successful.":
        return result

    sessions.append(session)

    if save_data(sessions, SESSIONS_FILE):
        return "Study session recorded successfully."

    sessions.pop()
    return "Session was not recorded because saving failed."


def calculate_total_minutes(learner_id):
    """Return the total recorded study minutes for one learner."""
    total = 0
    for session in sessions:
        if session.get("learner_id") == learner_id:
            total += session.get("minutes", 0)
    return total


def calculate_progress(sessions_for_learner, target):
    """Return (total minutes, percentage) or a clear error message."""
    if type(target) is not int or target <= 0:
        return "Invalid target: target must be a positive integer."

    total_minutes = sum(session.get("minutes", 0) for session in sessions_for_learner)
    percentage = (total_minutes / target) * 100
    return total_minutes, percentage


def show_progress():
    """Display each learner's total time and goal progress."""
    if not learners:
        print("No learners have been added yet.")
        return

    print("\n===== LEARNER PROGRESS =====")
    for learner in learners:
        learner_id = learner["id"]
        learner_sessions = [
            session for session in sessions
            if session.get("learner_id") == learner_id
        ]

        print(f"\nLearner: {learner['name']} ({learner_id})")
        print("Total study minutes:", calculate_total_minutes(learner_id))

        learner_goal = None
        for goal in goals:
            if goal.get("learner_id") == learner_id:
                learner_goal = goal
                break

        if learner_goal is None:
            print("Goal: Not set yet.")
        else:
            result = calculate_progress(learner_sessions, learner_goal["target"])
            if isinstance(result, str):
                print(result)
            else:
                total, percentage = result
                print("Goal:", learner_goal["target"], "minutes")
                print("Progress:", round(percentage, 2), "%")


def show_group_summary():
    """Display simple totals for the whole group."""
    total_minutes = sum(session.get("minutes", 0) for session in sessions)

    print("\n===== GROUP SUMMARY =====")
    print("Total learners:", len(learners))
    print("Total learning goals:", len(goals))
    print("Total study sessions:", len(sessions))
    print("Total group study minutes:", total_minutes)


def show_menu():
    print("\n===== STUDYCIRCLE =====")
    print("1. Add Learner")
    print("2. Set or Update Goal")
    print("3. Record Study Session")
    print("4. View Learner Progress")
    print("5. View Group Summary")
    print("6. Exit")


def main():
    """Run the main menu until the user chooses Exit."""
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            learner_id = input("Enter learner ID: ")
            name = input("Enter learner name: ")
            print(add_learner(learner_id, name))

        elif choice == "2":
            learner_id = input("Enter learner ID: ")
            try:
                target = int(input("Enter learning target in minutes: "))
                print(set_goal(learner_id, target))
            except ValueError:
                print("Error: Target must be a whole number.")

        elif choice == "3":
            learner_id = input("Enter learner ID: ")
            topic = input("Enter study topic: ")
            date_text = input("Enter date (YYYY-MM-DD): ")
            try:
                minutes = int(input("Enter study minutes: "))
                print(record_session(learner_id, topic, date_text, minutes))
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


if __name__ == "__main__":
    if data_is_ready():
        main()
    else:
        print("\nStudyCircle stopped to protect your existing data.")
        print("Please repair the damaged JSON file before restarting.")
