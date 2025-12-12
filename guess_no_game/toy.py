import random
n=random.randint(1,100)


guesses=0
a=-1
while(a!=n):
        guesses+=1
        a=int (input("guess the number : "))
        if(a>n):
            print("Enter the small no : ")
        elif(n>a):
            print("Enter the Large No :")
print(f"you guess the right No {n} In {guesses} Attempts")