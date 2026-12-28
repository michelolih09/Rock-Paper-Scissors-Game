import random

print("========= Rock Paper & Scissors game ===========")
# The Main Menu Allows the user to choose which item they want.
choice = True
while choice:
 print("1. Rock\n2. Paper\n3. Scissors")
 break
#Allows 2 players to make their choice
player1 = input("What is your choice,Player1?: ")
computer = random.choice(["1", "2", "3"])

if player1 == "1" and computer == "1":
 print(f"Result:", "Both chose Rocks")
 print("Tie")

elif player1 == "1" and computer == "2":
 print(f"Result:", "Paper covers Rock")
 print("computer wins")

elif player1 == "1" and computer == "3":
 print(f"Result:", "Rock crushes Scissors")
 print("Player1 wins")

elif player1 == "2" and computer == "1":
 print(f"Result:", "Paper covers Rock")
 print("Player1 wins")

elif player1 == "2" and computer == "2":
 print(f"Result:", "Both chose Paper")
 print("Tie")

elif player1 == "3" and computer == "1":
 print(f"Result:", "Rock crushes Scissors")
 print("computer wins")

elif player1 == "3" and computer == "2":
 print(f"Result:", "Scissors cut paper")
 print("Player 1 wins")

elif player1 == "2" and computer == "3":
 print(f"Result:", "Scissors cut Paper")
 print("computer wins")

elif player1 == "3" and computer == "3":
 print(f"Result:", "Both chose Scissors")
 print("Tie")
 
#Invalid choice of Rock,paper & Scissors
else:
 print("Invalid choice of Rock, Paper & Scissors")