'''
Worked example
Puzzle: Given ['AI', 'python', 'Python'], count occurrences of each topic without treating Python and python as different. First define how to normalise text; then use a dictionary to count. Explain why a set alone would not retain counts.

why dictionary instead of set: "A set is a collection of unique elements, which means it cannot store duplicate values. If I use a set to count occurrences, it will only keep one instance of each topic, losing the information about how many times each topic appears. A dictionary, on the other hand, gives me the ability to map each unique topic to its count, enabling me to retain the frequency of each topic in the list".

Practise
Solve a fresh string or list puzzle independently. Optionally practise a beginner Python problem on Firecode, where accessible; avoid paid features.
'''
study_topics = ['AI engineering', 'python', 'Python', 'AI engineering', 'python', 'Python', 'AI engineering', 'python', 'Python']

# Normalise the text to lowercase 
normalised_topics = [topic.lower() for topic in study_topics]

# Count occurrences of each topic
topic_counts = {}
for itemised, topic in enumerate(normalised_topics):
    topic_counts[topic] = topic_counts.get(topic, 0) + 1
    print(f"Item {itemised + 1}: '{topic}' has been counted. Current counts: {topic_counts}")
    