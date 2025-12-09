'''
the game is snake water gun 
1 for snake
-1 for water 
0 for gun
'''
import random

computer = random.choice([-1, 0, 1])
youstr = input("Enter your choice : ").lower()

youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "snake", -1: "water", 0: "gun"}

# ✅ Check for invalid input before using the dictionary
if youstr not in youDict:
    print("⚠️ Invalid input! Please enter only 's', 'w', or 'g'.")
else:
    you = youDict[youstr]

    print(f"You chose {reverseDict[you]} \nComputer chose {reverseDict[computer]}")

    if you == computer:
        print("It's a Draw!")
    elif (you == 1 and computer == -1) or \
         (you == -1 and computer == 0) or \
         (you == 0 and computer == 1):
        print("🎉 You Win!")
    else:
        print("💻 Computer Wins!")
