from library_operations import add_book, save_library, load_library, visualize_library, display_library
def display_menu():
    print("======================================================")
    print("Welcome to Your Personal Library Manager!")
    print("======================================================")
    print("What would you like to do?")
    print("1. Add a book")
    print("2. Save library to file")
    print("3. Load library from file")
    print("4. Visualize library by category")
    print("5. Display all books")
    print("6. Quit")
    print("======================================================")


def get_user_choice():
    while True:
        choice = input("Enter choice (1-6): ").strip()
        if choice in ['1', '2', '3', '4', '5', '6']:
            return choice
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


def main():
    # Load existing library or start with empty
    library = load_library()
    
    # Main application loop
    while True:
        try:
            display_menu()
            choice = get_user_choice()
            
            if choice == '1':
                add_book(library)
                
            elif choice == '2':
                save_library(library)
                
            elif choice == '3':
                library = load_library()
                
            elif choice == '4':
                visualize_library(library)
                
            elif choice == '5':
                display_library(library)
                
            elif choice == '6':
                print("\nThank you for using Personal Library Manager!")
                
                # Ask if user wants to save before quitting
                if library:  
                    save_choice = input("Do you want to save your library before quitting? (y/n): ").strip().lower()
                    if save_choice in ['y', 'yes']:
                        save_library(library)
                
                print("Goodbye!")
                break
                
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user.")
            print("Goodbye!")
            break
        except Exception as e:
            print(f"\nUnexpected error: {e}")
            print("Please try again.")


if __name__ == "__main__":
    main()