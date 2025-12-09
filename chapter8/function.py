# a=int(input("enter the first number : "))
# b=int(input("enter the second number : "))
# c=int(input("enter the third number : "))
# average=(a+b+c)/3
# print("the average is :",average)


# def fun():    #fuction definition
#     a=int(input("enter the first number : "))
#     b=int(input("enter the second number : "))
#     c=int(input("enter the third number : "))
#     average=(a+b+c)/3
#     print("the average is :",average)
    
# fun()  #function call
# fun()
# fun()

# def user():
#     name=input("enter your name :")
#     print("good morning ",name)
# user()

# def greet(name):
#     print("hello ",name)
#     return "greeted successfully" 
# a=greet("Ganesh")
# print(a)

# def new(name="Ganesh", greet="How are you "):
#     print("hello ",name)
#     print(greet)
# new("Anil","have a nice day")
# new()
# n=int(input("enter the number : "))
# for i in range(1,n+1):
#     print(" "*(n-i),end="")
#     print("*"*(2*i-1),end="")
#     print(" ")

# import math
# n=int(input("enter the number : "))
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print("the factorial is :",fact)

def factorial(n):
    if(n==0 or n==1):
        return 1
    return n*factorial(n-1)
n=int(input("enter the number : "))
print("the factorial is :",factorial(n))