# My Dirty Space
#Read a comma-separated line of study topics, trim unwanted spaces and display a clean list.

raw = "math, english, pysics, computer science"
#remove unwanted whitespace
cleaned_raw = raw.strip()

topics = cleaned_raw.split(',')
