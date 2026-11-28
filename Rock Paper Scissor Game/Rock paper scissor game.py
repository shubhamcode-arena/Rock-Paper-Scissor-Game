'''
WORKFLOW OF PROJECT
1) Input from User (Rock, Paper, Scissor)
2) Computer Choice (Computer will choose randomly not conditionally)
3) Print Result

Cases:

1. Rock
Rock - Rock = Tie
Rock - Paper = Paper Wins
Rock - Scissor = Rock Wins

2. Paper
Paper - Paper = Tie
Paper - Rock = Paper Wins
Paper - Scissor = Scissor Wins

3. Scissor
Scissor - Scissor = Tie
Scissor - Rock = Rock Wins
Scissor - Paper = Scissor Wins
'''


import random
item_list = ["Rock","Paper","Scissor"]

User_Choice = input("Enter Your Choice (Rock, Paper, Scissor): ").strip().lower()
Computer_Choice = random.choice(item_list).strip().lower()

print(f"User Choice = {User_Choice}, Computer Choice = {Computer_Choice}")

if User_Choice == Computer_Choice:
    print("Both chose same: Tie")

elif (User_Choice == "rock"):
    if (Computer_Choice == "paper"):
        print("Paper Covers Rock: Computer Wins")
    else:
        print("Rock Smashes Scissor: You Win")

elif (User_Choice == "paper"):
    if (Computer_Choice == "scissor"):
        print("Scissor Cuts Paper: Computer Wins")
    else:
        print("Paper Covers Rock: You Win")

elif (User_Choice == "scissor"):
    if (Computer_Choice == "rock"):
        print("Rock Smashes Scissor: Computer Wins")
    else:
        print("Scissor Cuts Paper: You Win")

else:
    print("Unexpected Error")