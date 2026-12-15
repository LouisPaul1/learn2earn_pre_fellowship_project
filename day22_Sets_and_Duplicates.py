# worked example
# topics = ['python', 'ai', 'python']; unique = set(topics) contains two topics. The expression 'python' in unique is True. If you need to show how many times Python was studied, the original list or a dictionary of counts is more suitable.

# Practise
# Take a list with repeated topic names. Produce the unique topics and check whether Python appears in the set.

# A list with repeated topic names
studied_topics = ["python", "ai", "git", "python", "loops", "ai"]

# Produce the unique topics using a set
unique_topics = set(studied_topics)

# Check whether 'python' appears in the set
has_python = "python" in unique_topics

print("Studied topics:", studied_topics)
print("Unique topics:", unique_topics)
print("Is 'python' in unique_topics?", has_python)
