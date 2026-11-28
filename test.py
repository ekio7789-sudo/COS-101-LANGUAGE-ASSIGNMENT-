import random


scissors = ("Scissors was played")
rock = ("Rock was played")
paper = ("Paper was played")

choice = input("What do you choose? Type 0 for rock, 1 for paper, 2 for scissors.\n ")

computer_choice = random.randint(0,2)

if choice == computer_choice:
    print(f"You played {choice}")
    print(f"Computer played {computer_choice}")
    print("Outcome is a draw")

elif choice == 0 and computer_choice == 1:
    print("You played rock")
    print("Computer played paper")
    print("Computer won You lose")

elif choice == 0 and computer_choice == 2:
    print("You played rock")
    print("Computer played scissors")
    print("You won Cmputer lose")

