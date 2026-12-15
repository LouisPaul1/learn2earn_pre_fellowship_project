#Take a name entered with extra spaces, clean it and print a short personalised learning report using an f-string.
#  name = ' Ada '; cleaned = name.strip(); minutes = 40; report = f'{cleaned} studied for {minutes} minutes.' The displayed name no longer contains unwanted spaces. Compare 'Python'.lower() with 'python'.
name = ' Ada '
cleaned = name.strip()
minutes = 40
report = f'{cleaned} studied for {minutes} minutes.'
print(report)
print('Python'.lower() == 'python')
