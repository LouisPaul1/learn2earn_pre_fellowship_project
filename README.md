# MAIN STUDYCIRCLE FINAL PROJECT

## StudyCircle — Learning Progress Tracker

**Final Pre-Fellowship Study Project**  
**Language:** Python 3  
**Application type:** Command-line application  
**Storage:** Local JSON files  
**Level:** Beginner-friendly
**BY:** Louis Paul Chiemezie

## 1. Project Overview

StudyCircle is a beginner-friendly and simple learning progress tracker built in Python. It helps learners record study activity, set learning targets, and review  progress.
The project brings together practical skills covered during my pre-fellowship course, including:

- Variables, conditions, loops, and functions
- Lists and dictionaries
- Input validation and error handling
- Reading and writing files
- JSON data storage
- Modular program structure
- Testing and debugging

## 2. Features

1. **Add Learner** — It creates a learner record with a unique ID and non-empty name.
2. **Set or Update Goal** — It stores a positive study time target for a known learner. Setting a goal again updates the existing goal rather than creating duplicates.
3. **Record Study Session** — It records learner ID, topic, date, and non-negative whole minutes. It rejects unknown learners and invalid fields.
4. **View Learner Progress** — It shows total study minutes and percentage of the learner's goal completed.
5. **View Group Summary** — It displays learner, goal, and session counts, plus total group study minutes.
6. **Save and Reload Records** — It stores records locally in JSON files and loads them when the application starts.

## 3. Project Files

```text
studycircle_final_project
├── main.py
├── main_beginner.py
├── learners.json
├── goals.json
├── sessions.json
├── README.md
├── final_demonstration_and_readiness_check
├── TEST_LOG.md
└── tests/
    └── test_studycircle.py
```

The JSON files contain lists of records. For example, a session looks like:

```json
{
    "learner_id": "L01",
    "topic": "Python",
    "date": "2026-12-14",
    "minutes": 30
}
```

## 4. Requirements

- Python 3.10 or later is recommended.
- No third-party packages are required to run the application.
- `pytest` is optional and only needed to run the automated tests.

## 5. How to Run

1. Download or clone this project from GitHub.
2. Open the `study_circle` folder in VS Code or a terminal.
3. Run:

   ```bash
   python main.py
   ```

4. Select a menu option and follow the prompts.

On Windows, if `python` is not recognised, try:

```powershell
py main.py
```

## 6. Example User Journey

Try the following demonstration:

1. Add learner ID `L01`, name `Ada`.
2. Set Ada's goal to `120` minutes.
3. Record a session with topic `Python`, date `2026-12-14`, and `30` minutes.
4. View learner progress.

Expected calculation:

- Total study time = 30 minutes
- Goal = 120 minutes
- Progress = (30 / 120) × 100 = **25%**

Exit the program and run it again to check that the records remain saved.

## 7. Validation and Data Safety

StudyCircle checks that:

- Learner IDs and names are not blank.
- Learner IDs are unique.
- A goal belongs to an existing learner.
- Goals are positive integers.
- A session belongs to an existing learner.
- Session topics are not blank.
- Dates use the `YYYY-MM-DD` format and represent valid dates.
- Session minutes are non-negative integers.
- Invalid JSON prevents the application from starting, rather than silently replacing the damaged data.

The program saves the complete JSON list using write mode (`"w"`). It does not append a second complete JSON list to the same file.
**Data note:** The JSON files are local project data. Kindly back them up before manually editing or resetting them. This prototype does not include user accounts, encryption, or cloud backup.

## 8. Run the Tests

Install pytest if it is not already installed:

```bash
python -m pip install pytest
```

From the project folder, run:

```bash
python -m pytest -v
```

The tests check learner creation, duplicate IDs, goal validation, session validation, totals, and progress calculations.

## 9. Known Limitations

- StudyCircle runs in the terminal and does not have a graphical interface.
- Data is stored locally in JSON files.
- There is no login system or multi-user access control.
- There is no cloud synchronisation or automatic backup.
- The project is a learning prototype and has not been designed for production use.

## 10. Future Improvements

Possible next steps include:

- Add a graphical user interface.
- Move from JSON files to SQLite or another database.
- Add stronger data backup and recovery.
- Add more automated tests and edge-case checks.
- Add progress charts and optional study reminders.

## 11. AI-Use Disclosure

AI assistance was used for learning support, reviewing code, debugging, and preparing documentation. I reviewed the suggestions, adapted the recommendations and code adjustment to my project, and remain responsible for understanding, testing, and maintaining the final work.

## 12. Learning Reflection

The most challenging part was keeping validation, persistence, and progress calculations organised so invalid data would not enter saved records and totals would remain accurate after reloading.

I discovered a JSON storage bug when I changed (`"w"`)to append mode (`"a"`), thereby causing multiple JSON lists to be joined together. I corrected the issue by using write mode (`"w"`) to save the complete updated list and repairing the affected file.
I also had issues with the file path; the most noticeable was with my test file. I ran python -m pytest -v on PS C:\Users\User\Desktop\practice\Learn2earn_projects instead PS C:\Users\User\Desktop\practice\Learn2earn_projects\studycircle_final_project> and encountered the error message below:
"" PS C:\Users\User\Desktop\practice\Learn2earn_projects> python -m pytest -v
========================================================= test session starts ==========================================================
platform win32 -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- C:\Program Files\Python315\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\User\Desktop\practice\Learn2earn_projects
collected 6 items / 1 error  

================================================================ ERRORS ================================================================
_________________________________ ERROR collecting studycircle_final_project/tests/test_studycircle.py _________________________________
..\..\..\AppData\Roaming\Python\Python315\site-packages\_pytest\python.py:528: in importtestmodule
    mod = import_path(
..\..\..\AppData\Roaming\Python\Python315\site-packages\_pytest\pathlib.py:640: in import_path
    importlib.import_module(module_name)
C:\Program Files\Python315\Lib\importlib\__init__.py:88: in import_module
    return_bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
&lt;frozen importlib._bootstrap&gt;:1389: in_gcd_import
    ???
&lt;frozen importlib._bootstrap&gt;:1353: in _find_and_load
    ???
&lt;frozen importlib._bootstrap&gt;:1249: in _find_and_load_unlocked
    ???
&lt;frozen importlib._bootstrap&gt;:857: in_load_unlocked
    ???
..\..\..\AppData\Roaming\Python\Python315\site-packages\_pytest\assertion\rewrite.py:176: in exec_module
    source_hash, co =_rewrite_test(fn, self.config)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
..\..\..\AppData\Roaming\Python\Python315\site-packages\_pytest\assertion\rewrite.py:339: in_rewrite_test
    tree = ast.parse(source, filename=strfn)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Program Files\Python315\Lib\ast.py:46: in parse
    return compile(source, filename, mode, flags,
E     File "C:\Users\User\Desktop\practice\Learn2earn_projects\studycircle_final_project\tests\test_studycircle.py", line 90
E       '''
E       ^^^
E   SyntaxError: (unicode error) 'unicodeescape' codec can't decode bytes in position 24-25: truncated \UXXXXXXXX escape
======================================================= short test summary info ========================================================
ERROR studycircle_final_project/tests/test_studycircle.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
=========================================================== 1 error in 6.93s ===========================================================""

Reviewing the program encouraged me to check inputs before updating or saving data and to make the instructions clearer. I have grown in my understanding of how small functions and explicit validation make programs easier to debug and maintain.

My next learning goal is to write broader automated tests and handle more edge cases confidently.

---

**Author:** Student project completed as part of my Python pre-fellowship learning  
**Project status:** Beginner learning prototype; continue testing before presenting as fully verified
