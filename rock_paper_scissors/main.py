import random
from visuals import logo, game_art

print(logo)
choices = ["rock", "paper", "scissors"]
player_choice = input("Enter a choice (rock, paper, scissors): ").lower()
comp_choice = random.choice(choices)
if player_choice not in choices:
    print(f"Invalid input: {player_choice}. Please check your spelling.")
else:
    print(f"\nPlayer choice: {game_art[player_choice]}")
    print(f"Computer choice: {game_art[comp_choice]}")
    if player_choice == comp_choice:
        print("It's a Tie!")
    elif player_choice == "rock":
        print("Rock smashes scissors! You Win!") if comp_choice == "scissors" else print("Paper covers rock! You Lose!")
    elif player_choice == "paper":
        print("Paper covers rock! You Win!") if comp_choice == "rock" else print("Scissors cuts paper! You Lose!")
    else:
        print("Scissors cuts paper! You Win!") if comp_choice == "paper" else print("Rock smashes scissors! You Lose!")