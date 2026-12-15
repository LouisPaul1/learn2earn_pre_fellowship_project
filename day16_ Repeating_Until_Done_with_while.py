# Repeating Until Done with While Loops
choice = ''
while choice != 'exit':
    print("\n--- Study Menu ---")
    print("1. View goal")
    print("2. Log minutes")
    print("3. Check progress")
    choice = input("Type 'exit' to quit: ").strip().lower()
    