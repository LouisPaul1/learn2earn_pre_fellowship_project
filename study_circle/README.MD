# StudyCircle

## About the project

StudyCircle is a beginner-friendly Python application for managing learners, learning goals and study sessions.

It helps users record learning activities and calculate the total study minutes for each learner.

## Features

- Add learners with unique IDs.
- Set learning targets.
- Record study sessions.
- Validate learner and session information.
- Calculate total study minutes.
- View individual learner progress.
- View group study summaries.
- Save records using JSON files.
- Load saved records when the application restarts.

## Requirements

- Python 3
- Visual Studio Code or another Python editor
- No external Python packages are required.

## Project files

- `main_improved.py` – Main application.
- `learners.json` – Stores learner records.
- `goals.json` – Stores learning goals.
- `sessions.json` – Stores study sessions.
- `test_log.md` – Records acceptance test results.

## How to run the application

1. Install Python 3.
2. Open the StudyCircle folder in Visual Studio Code.
3. Open the terminal.
4. Run:

   `python main_improved.py`

5. Follow the menu instructions.

If your computer uses the Python launcher differently, use the Python command that works on your system.

## How to use StudyCircle

1. Choose option 1 to add a learner.
2. Choose option 2 to set a learning goal.
3. Choose option 3 to record a study session.
4. Choose option 4 to view learner progress.
5. Choose option 5 to view the group summary.
6. Choose option 6 to exit.

## Data storage

StudyCircle uses JSON files to save learners, goals and sessions.

The application loads existing records when it starts. If a JSON file is damaged, the application displays a warning and stops to protect the existing data.

Keep backups of your JSON files.

## Known limitations

- StudyCircle is a local command-line application.
- It does not have online accounts or user authentication.
- It does not use an online database.
- Data is stored in local JSON files.
- It does not provide cloud synchronisation.
- Multiple users cannot work on shared records simultaneously.

## AI-use disclosure

AI assistance was used to support learning, understand Python concepts, structure documentation and review code.
The developer is responsible for reviewing, understanding, testing and validating the final application.

## Project status

StudyCircle is a learning project and prototype. Its features should be tested before it is used to manage important real-world records.
