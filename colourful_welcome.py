# This function prints a welcome message in a visually attractive way.
# It uses an f-string to embed variables directly into the text.
def print_colorful_welcome(name):
    # ASCII art for a simple banner.
    print("\n" + "="*40)
    print("  Welcome to My Python Projects!  ")
    print("="*40 + "\n")
    
    # Using an f-string for a personalized message.
    print(f"Hello, {name}! This repository is a collection of my coding exercises and simple programs.")
    print("Feel free to explore and provide feedback.\n")

# This part of the code runs when the script is executed.
if _name_ == "_main_":
    # The program asks for the user's name.
    # This shows basic user input handling.
    try:
        user_name = input("Enter your name to see a welcome message: ")
        print_colorful_welcome(user_name)
    except EOFError:
        print_colorful_welcome("Coder") # Default name for non-interactive environments
