#---------------------problem1--------------------
# n=int(input("enter the number : "))
# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")

#---------------------problem2--------------------
# l=["apple","banana","mango","grapes","ananas","guava"]
# for i in l:
#     if(i.startswith('g')):
#         print("fruit name starts with a :",i)

#---------------------problem3--------------------
# n=int(input("enter the number : "))
# i=1
# while(i<=10):
#     print(f"{n}x{i}={n*i}")
#     i+=1

#---------------------problem4--------------------
# n=int(input("enter the number : "))
# for i in range(2,n):
#     if(n%i==0):
#         print("not a prime number")
#         break
# else:
#     print("prime number")

#---------------------problem5--------------------
# n=int(input("enter the number : "))
# sum=0
# i=1
# while(i<=n):
#     sum=sum+i
#     i+=1
# print("the sum is :",sum)

# n=int(input("enter the number : ")) 
# for i in range(1,n+1):
#     print("*"*(n-i),end="")
#     print(" "*(2*i-1),end="")
#     print(" ")

# n=int(input("enter the number : "))
# for i in range(1,n+1):
#     print("*"* i)

# n=int(input("enter the number : "))
# for i in range(1,n+1):
#     if(i==1 or i==n):
#         print("*"* n, end="")
#     else:
#         print("*",end="")
#         print(" "*(n-2),end="")
#         print("*",end="")
#     print(" ")

n=int(input("enter the number : "))
for i in range(1,11):
    print(f"{n} x {11-i} = {n*(11-i)}")
    