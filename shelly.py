# Menu Program
def display_menu():
    print("\nMenu:")
    print("1. Display Records")
    print("2. Add a New Record")
    print("3. Exit")
# Main Program
while True:
    display_menu()
    choice = input("Enter your choice: ")
    if choice == "1":
        print("\nOption 1 selected: Display Records (to be implemented)")
        # Code for reading and displaying records will be added here
    elif choice == "2":
        print("\nOption 2 selected: Add a New Record (to be implemented)")
        # Code for adding a new record will be added here
    elif choice == "3":
        print("\nExiting the program. Goodbye!")
        break
    else:
        print("\nInvalid choice. Please try again.")
        
