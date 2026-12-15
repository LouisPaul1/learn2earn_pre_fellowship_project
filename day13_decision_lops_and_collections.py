# Worked example
#For minutes = 75 and target = 60, first test if minutes == 0; otherwise check if minutes >= target; otherwise report In Progress. The result is Completed. Now use minutes = 30 and then 0 to reach every branch.
#Practice
# Write a script that labels study progress as Not Started, In Progress or Completed based on recorded minutes and a target.

study_minutes = 75
study_target = 60

# Compare the student's completed minutes with their target using comparison operators. Predict the results before running them.
if study_minutes == 0:
    print("Student has not started or completed any minutes.")
elif study_minutes >= study_target:
    print("Student has met or exceeded their target, congratulations!")
else:
    print("Student has not met their target but is in progress.")
    