import random
choices=['rock','paper','scissor']
computerchoices=random.choice(choices)
playerchoice=input("choose:rock,paper or scissor:").lower()
if playerchoice in choices:
    if playerchoice == computerchoices:
        print("its tie")
    elif(
        (playerchoice == "rock" and computerchoices == "scissor")or
        (playerchoice == "scissor" and computerchoices == "paper")or
        (playerchoice == "paper" and computerchoices == "rock")
        ):
         print("player is win")
    else:
         print("computer is win")
else:
     print("invalid choice")
