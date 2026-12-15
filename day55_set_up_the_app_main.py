'''

This is the main entry point for the study_circle application.
It initializes the application and starts the main loop.'''


def show_menu():
    print("\n===== STUDYCIRCLE =====")
    print("1. Add Learner")
    print("2. Set Goal")
    print("3. Record Session")
    print("4. View Progress")
    print("5. Exit")


def main():
    while True:
        show_menu()

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            print("Add Learner: Feature under construction.")

        elif choice == "2":
            print("Set Goal: Feature under construction.")

        elif choice == "3":
            print("Record Session: Feature under construction.")

        elif choice == "4":
            print("View Progress: Feature under construction.")

        elif choice == "5":
            print("Thank you for using StudyCircle. Goodbye!")
            break

        else:
            print("Invalid choice. Please select between 1 and 5.")

show_menu()
main()

