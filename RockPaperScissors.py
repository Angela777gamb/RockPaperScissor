import random

options = ("rock", "paper", "scissors")
player = None
computer = random.choice(options)
working = True


while working:
    while player not in options:
        player = input("rock, paper, scissors? \n")

    print("Computer chose " + computer)

    if player == computer:
        print("its a tie")
    elif player == "rock" and computer == "scissors":
        print("you win")
    elif player == "rock" and computer == "paper":
        print("you lost")
    elif player == "paper" and computer == "scissors":
        print("you lost")
    elif player == "paper" and computer == "rock":
        print("you win")
    elif player == "scissors" and computer == "paper":
        print("you win")
    elif player == "scissors" and computer == "rock":
        print("you lost")
    if not input("play again? (y/n) \n").lower() == "y":
        working = False
        print("Thanks for playing")