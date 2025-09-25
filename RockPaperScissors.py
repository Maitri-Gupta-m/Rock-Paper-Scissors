import random

# Choices available
choices = ["rock", "paper", "scissors"]

# Initialize scores
user_score = 0
computer_score = 0

print("Welcome to Rock, Paper, Scissors!")
print("Instructions: Choose rock, paper, or scissors to play.")

while True:
    # User input
    user_choice = input("\nEnter your choice (rock/paper/scissors): ").lower()
    if user_choice not in choices:
        print("Invalid choice! Please try again.")
        continue

    # Computer choice
    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    # Determine winner
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "scissors" and computer_choice == "paper") or
        (user_choice == "paper" and computer_choice == "rock")
    ):
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    # Display scores
    print(f"Score -> You: {user_score} | Computer: {computer_score}")

    # Ask to play again
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing! Final Score -> You: {} | Computer: {}".format(user_score, computer_score))
        break