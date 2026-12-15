# Worked example
# For raw = 'Python, loops, , strings ', raw.split(',') creates four pieces. Applying strip to each gives 'Python', 'loops', '', 'strings'. Ignore the empty result so your final list contains three real topics.
# Practise
#Read a comma-separated line of study topics, trim unwanted spaces and display a clean list.

raw_name = "   aDa   oBi  "
raw_status = "  DONE "

clean_name = " ".join(raw_name.split()).title()
clean_status = raw_status.strip().lower()

print(f"Cleaned Name:   '{clean_name}'")     # 'Ada Obi'
print(f"Cleaned Status: '{clean_status}'")   # 'done'


raw = "Python, loops, , , strings "
 # Remove unwanted  whitespace
cleaned_raw = raw.strip()
topics = cleaned_raw.split(',')


# Split the cleaned string by commas and strip each topic
study_topics = [topic.strip() 
                for topic in cleaned_raw.split(',') 
                if topic.strip()
                ] 
print("Cleaned Study Topics:")
for i, topic in enumerate(study_topics):
    print(f"{i + 1}. {topic}")

    