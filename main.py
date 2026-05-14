import sys
import random
print("****************************************************")
print("*******  Welcome to Rock Paper Scissors  **********")
print("****************************************************\n")

play_or_not = input("Do you want to play? ").strip().lower()
if play_or_not not in ['yes', 'y']:
    print("Maybe next time. See you!")
    sys.exit()
    
choices = ["rock", "paper", "scissors"]

print("Type 'quit' or 'q' anytime to exit.\n")

while True:
    user_choice = input("Rock, Paper, Scissors? ").lower()
    
    # Exit option
    if user_choice in ['quit', 'q', 'exit']:
        print("Thanks for playing! 👋")
        break

    # Validate input
    if user_choice not in choices:
        print("Invalid choice! Please type: rock, paper or scissors.")
        continue

    # Computer Choice
    computer_choice = random.choice(choices)
    print(f"\nYou:      {user_choice.capitalize()}")
    print(f"\nComputer: {computer_choice.capitalize()}")

    # Game Logic
    if user_choice == computer_choice:
        print("🤝 It's a Tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("🎉 You Win!")
    else:
        print("😢 You Lose!")

    print("-" * 40)