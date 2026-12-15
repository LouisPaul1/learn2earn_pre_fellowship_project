# StudyCircle Acceptance Test Log

Run tests with: `python -m pytest -v`

Record the actual result after running the tests. Do not mark a test as passed before executing it.

- [ ] Add valid learner — expected: success
- [ ] Reject blank learner name — expected: validation error
- [ ] Reject duplicate learner ID — expected: validation error
- [ ] Reject zero or negative goal — expected: validation error
- [ ] Reject goal for unknown learner — expected: validation error
- [ ] Reject session with negative minutes — expected: validation error
- [ ] Reject invalid calendar date — expected: validation error
- [ ] Calculate correct total and progress — expected: 60 minutes and 60% of a 100-minute goal
- [ ] Reject zero progress target — expected: clear error message
- [ ] Update an existing goal without creating a duplicate — expected: one updated goal
- [ ] Save and load session JSON — expected: valid list retained

Actual run date:
Python version:
Pytest version:
Passed:
Failed:
Notes / fixes:
