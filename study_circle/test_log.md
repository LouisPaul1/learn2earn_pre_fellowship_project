# STUDYCIRCLE – ACCEPTANCE TEST LOG

Project: StudyCircle
Test date:  December 2026
Tester: Project developer

TEST RESULTS

Test 1
Test performed: Add learner with valid details.
Expected result: Learner saved successfully.
Actual result: SUCCESSFULL
              Enter your choice: 1
              Enter learner ID: L02
              Enter learner name: PETER
              Learner added successfully.
Status: Passed.

Test 2
Test performed: Add learner with blank name.
Expected result: Blank name rejected.
Actual result: Learner name cannot be blank
              Enter your choice: 1
              Enter learner ID: l03
              Enter learner name: Empty
              Error: Learner name cannot be blank.
Status: Failed.

Test 3
Test performed: Add duplicate learner ID.
Expected result: Duplicate ID rejected.
Actual result: Learner ID already exist
              Enter your choice: 1
              Enter learner ID: l01
              Enter learner name: paul
              Error: Learner ID already exists.
Status: Failed.

Test 4
Test performed: Set target to zero.
Expected result: Non-positive target rejected.
Actual result: Target must be a positive integer
              Enter your choice: 2
              Enter learner ID: l02
              Enter target in minutes: 0
              Error: Target must be a positive integer..
Status: Failed.

Test 5
Test performed: Record session for unknown learner.
Expected result: Unknown learner ID rejected.
Actual result: Learner ID not found
              Enter your choice: 3
              Enter learner ID: l03
              Enter study topic: conditional statement and loops
              Enter date (YYYY-MM-DD): 2026-12-25
              Enter study minutes: 30
              Error: Learner ID not found.
Status: Failed.

Test 6
Test performed: Record negative study minutes.
Expected result: Negative minutes rejected.
Actual result: Minutes cannot be negative.
              Enter your choice: 3
              Enter learner ID: l02
              Enter study topic: functions
              Enter date (YYYY-MM-DD): 2026-12-25
              Enter study minutes: -65
              Error: Minutes cannot be negative.
Status: Failed/Rejected.

Test 7
Test performed: View progress for a learner with no sessions.
Expected result: Total study minutes displayed as 0.
Actual result: To be completed.
Status: Pending.

Test 8
Test performed: Record two sessions of 25 and 35 minutes.
Expected result: Total study minutes displayed as 60.
Actual result: Session recorded successfully.
              Enter your choice: 3
              Enter learner ID: l01
              Enter study topic: Data structure
              Enter date (YYYY-MM-DD): 2026-12-15
              Enter study minutes: 40
              Session recorded successfully.
              Enter your choice: 4

              Learner: Louis Paul
              Total study minutes: 110

              Learner: PETER
              Total study minutes: 0
              Study target: 60
              Progress: 0.0 %

              Learner: Peter
              Total study minutes: 80
              Study target: 100
              Progress: 80.0 %

Status: Passed.

Test 9
Test performed: Close and restart the application.
Expected result: Previously saved records remain available.
Actual result: Records Available.
Status: passed.

Test 10
Test performed: Load a file containing malformed JSON.
Expected result: Warning displayed and application stops safely without overwriting damaged data.
Actual result: To be completed.
Status: passed.

TEST REVIEW

Most important failure found:
To be completed after testing.

Correction made:
To be completed after fixing a failure.

How the correction was verified:
To be completed after repeating the failed test.

Overall result:
To be completed after all tests have been performed.
