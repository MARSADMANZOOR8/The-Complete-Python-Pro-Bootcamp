import random

choices = ["Rock", "Paper", "Scissors"]

user_choice = int(input("Enter 0 for Rock, 1 for Paper, 2 for Scissors: "))
computer_choice = random.randint(0, 2)

print("You:", choices[user_choice])
print("Computer:", choices[computer_choice])

if user_choice == computer_choice:
    print("Draw")
elif user_choice == 0 and computer_choice == 2:
    print("You win")
elif user_choice == 2 and computer_choice == 0:
    print("You lose")
elif user_choice > computer_choice:
    print("You win")
else:
    print("You lose")
