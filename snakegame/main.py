
import random
computer=random.choice([-1,0,1])
youstr=input("Enter your choice :")
youDict={"s":1,"w":-1,"g":0}
reverseDict={1:"snake", -1:"water", 0:"gun"}

#check valid input 
if youstr not in youDict:
    print("Invalid Input! You Lose!")
else:
    you=youDict[youstr]
    print(f"you chose {reverseDict[you]} \n computer chose {reverseDict[computer]}")

    if(you==computer):
        print("It's a Draw!")
    else:
        if(you==1 and computer==-1):
            print("You Win!")
        elif(you==-1 and computer==0):
            print("You Win!")
        elif(you==0 and computer==1):
            print("You Win!") 
        else:
            print("Computer Wins!")


