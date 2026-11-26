# ==========================================
#  OMAR SADAT - My First World-Class Project
#  Computer Science | Nangarhar University
# ==========================================

def show_banner():
    print("=" * 50)
    print("  🌟  WELCOME TO OMAR SADAT'S PROJECT  🌟")
    print("  Computer Science - Nangarhar University")
    print("=" * 50)

def about_me():
    print("\n👋 Hello! I am Omar Sadat")
    print("📍 From: Nangarhar, Afghanistan")
    print("🎓 Student: Computer Science")
    print("💻 Skills: Python, GitHub, Problem Solving")
    print("🎯 Dream: Become a Great Software Engineer")

def my_projects():
    print("\n📂 MY PROJECTS:")
    print("1. Calculator App")
    print("2. Number Guessing Game")
    print("3. To-Do List App")
    print("4. Coming Soon... AI Project!")

def calculator():
    print("\n🧮 CALCULATOR")
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")

def guessing_game():
    import random
    print("\n🎮 GUESSING GAME - Guess 1 to 10")
    secret = random.randint(1, 10)
    guess = int(input("Your guess: "))
    if guess == secret:
        print("🎉 WOW! You are a Genius! Correct!")
    else:
        print(f"Oops! It was {secret}. Try again!")

# Main Menu
show_banner()
while True:
    print("\n--- MENU ---")
    print("1. About Me")
    print("2. My Projects")
    print("3. Calculator")
    print("4. Guessing Game")
    print("5. Exit")
    choice = input("Choose 1-5: ")

    if choice == "1":
        about_me()
    elif choice == "2":
        my_projects()
    elif choice == "3":
        calculator()
    elif choice == "4":
        guessing_game()
    elif choice == "5":
        print("\nThank you for visiting! - Omar Sadat ❤️")
        break
    else:
        print("Please choose 1 to 5")