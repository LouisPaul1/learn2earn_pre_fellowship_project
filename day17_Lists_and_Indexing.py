# Lists and Indexing
# Worked example
# topics = ['loops', 'strings']; topics.append('functions') gives three topics. topics[0] is 'loops'. Accessing topics[7] fails because the index does not exist. Print len(topics) to find the current number of items.

# Practise
# Create a list of five study topics. Add one, remove one, display them in order and explain an out-of-range index error.

study_topics = ['loops','strings', 'lists', 'indexing', 'variables']
# Add one topic to the end of the list
study_topics.append('functions')
study_topics.append('classes')
# Remove one topic from the list
study_topics.remove('strings')
# Display the updated topics in order
print("Study Topics:")
for i, topic in enumerate(study_topics):
    print(f"{i + 1}. {topic}")
print(f"Total topics: {len(study_topics)}")
