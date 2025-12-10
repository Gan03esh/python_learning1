import random
n=random.randint(1,100)
a=-1
guesses=0
while(a!=n):
    guesses+=1
    a=int(input("Guess The number :"))
    if(a>n):
        print("Enter Lower No Please :")
    elif(a<n):
        print("Enter Higher No Please :")
print(f"You Guess the Number {n} Correctly At {guesses} Attempt")