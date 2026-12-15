# Start sessions = []. 'Add' appends a valid integer duration, 'List' prints each duration, 'Total' uses sum or a loop, and 'Exit' ends the program. If the user asks for a total before adding anything, show 0 rather than crashing.

#Practise
# Build a menu that adds study durations, displays all entries and shows the sum. Test an empty list and an invalid menu option.

sessions = []
while True:
    print("\nMenu:")
    print("1. Add a study session duration (in minutes)")
    print("2. List all study session durations")
    print("3. Show total study time")
    print("4. Exit")
    
    choice = input("Choose an option (1-4):  ")
    
    if choice == '1':
        try:
            duration = int(input("Enter the duration of the study session in minutes: "))
            sessions.append(duration)
            print(f"Added {duration} minutes.")
        except ValueError:
            print("Please enter a valid integer for the duration.")
    
    elif choice == '2':
        if sessions:
            print("Study Session Durations:")
            for i, duration in enumerate(sessions):
                print(f"{i + 1}. {duration} minutes")
        else:
            print("No study sessions recorded yet.")
    
    elif choice == '3':
        total_time = sum(sessions)
        print(f"Total study time: {total_time} minutes")
    
    elif choice == '4':
        print("Exiting the program.")
        break
    
    else:
        print("Invalid option. Please choose a number between 1 and 4.")
        