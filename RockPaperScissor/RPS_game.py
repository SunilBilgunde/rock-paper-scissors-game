import random

Choice = ['Rock','Paper','Scissor']

print("Welcome to the Rock-Paper-Scissors Game")
computer = random.choice(['Rock','Paper','Scissor'])
you = input("Enter your choice: ")

if you not in Choice:
    print("Invalid choice, Please enter Rock, Paper, or Scissor.")
else:
    print(f"Computer choosed {computer}")
    print(f"You have choosed {you}")

    if computer == you:
        print("It is a draw")
    else:
        if computer == 'Rock' and you == 'Paper':
            print("You win")
        elif computer == 'Scissor' and you == 'Rock':
            print("You win")
        elif computer == 'Paper' and you == 'Scissor':
            print("you win")
        else:
            print("you lose")