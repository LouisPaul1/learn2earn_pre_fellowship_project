# course = ('Python', 'PY101') stores a fixed code and title. goals = ['loops'] can grow with goals.append('functions'). Trying to replace course[0] raises a TypeError. The type choice communicates how the data should behave.

# Practise
# Represent a fixed subject-and-code pair as a tuple. Use a list for changing learning goals. Explain your choices.

# Fixed subject-and-code pair -> Tuple (immutable)
course = ('python', 'PY101')
# Changing learning goals -> List (mutable)
goals = ['loops']
goals.append('functions')

print(f"Course: {course[0].title()} ({course[1]})")
print("Learning Goals:")
for i, goal in enumerate(goals, start=1):
    print(f"{i}. {goal}")

    