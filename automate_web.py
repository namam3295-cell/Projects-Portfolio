import webbrowser

# Using a dictionary to store websites
websites = {
    "gemini": "https://gemini.google.com/app",
    "youtube": "https://www.youtube.com/",
    "leetcode": "https://leetcode.com/problemset/"
}

def interface():
    print("__________________________________________")
    print("\n🖥️  --- Your OS activated, Sir! --- 🖥️")
    print("1. Open Web 🌐")
    print("/n")
    print("2. Add a new website ➕")
    print("/n")
    print("3. Delete a website 🗑️")
    print("/n")
    print("4. Exit ❌")
    print("/n")
    print("__________________________________________")
    choice = input(">>> YOUR CHOICE: ")
    
    if choice == "1":
        open_web()
    elif choice == "2":
        new_web()   
    elif choice == "3":
        del_web()
    elif choice == "4":
        print("Goodbye! 👋")
        return
    else:
        print("⚠️ Please enter a valid choice.")
    
    interface() # Loop back to main menu

def open_web():
    print("\nAvailable websites:")
    # Display keys dynamically
    keys = list(websites.keys())
    for i, name in enumerate(keys, 1):
        print(f"{i}. {name.capitalize()}")
    
    choice = input(">>> SELECT BY NUMBER: ")
    
    # Validate input is a number and within range
    if choice.isdigit() and 1 <= int(choice) <= len(keys):
        selected_key = keys[int(choice) - 1]
        webbrowser.open(websites[selected_key])
        print(f"Opening {selected_key}...")
    else:
        print("Invalid choice.")

def new_web():
    name = input("Enter the name of the website: ").lower()
    link = input("Enter the link (include https://): ")
    websites[name] = link
    print(f"Website '{name}' added successfully!")

def del_web():
    name = input("Enter the name of the website to delete: ").lower()
    if name in websites:
        del websites[name]
        print(f"Website '{name}' deleted successfully!")
    else:
        print(f"Website '{name}' not found!")

# Start the program
interface() 