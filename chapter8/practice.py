# def num(num1,num2,num3):
#     if(num1>num2)and (num1>num3):
#         return num1
#     elif(num2>num1)and (num2>num3):
#         return num2
#     else:
#         return num3
# num1=int(input("Enter first number:"))
# num2=int(input("Enter second number:")) 
# num3=int(input("Enter third number:"))
# print(f"the gretest number is : {num(num1,num2,num3)}")

#-----------------------problem 2----------------------------

# def F_C(f):
#     return 5*(f-32)/9  #formula for conversion of fahrenheit to celsius
# f=int(input("Enter temperature in Fahrenheit:"))
# c=F_C(f)
# print(f"The temperature in Celsius is : {round(c,2)}°C")

#-----------------------problem 3----------------------------

# print ("a")
# print ("b")
# print ("c",end="")
# print ("d",end="")  # end="" is used to avoid new line after print statement

#-----------------------problem 4----------------------------   

# def sum(n):
#     if (n==1):
#         return 1
#     return sum(n-1)+n
# print(sum(5))

#-----------------------problem 5----------------------------

# def multi(n):
#     if(n==1):
#         return 1
#     return multi(n-1)*n
# print(multi(5))

#-----------------------problem 6----------------------------

# def pattern(n):
#     if(n==0):
#         return
#     print("*"*n)
#     pattern(n-1)
# pattern(5)

#-----------------------problem 7---------------------------
# n=5
# for i in range(1,n):
#     print("*"*i ,end="")
#     print(""*(n-i))

#-----------------------problem 8---------------------------

# def inch_cms(n):
#     return n*2.54  #formula for conversion of inches to centimeters
# n=int(input("Enter length in inches:"))
# print(f"The length in centimeters is : {inch_cms(n)} cm")

#-----------------------problem 9---------------------------

# def rem(l ,word):
#     n=[]
#     for item in l:
#         if not(item==word):
#             n.append(item.strip(word))
#     return n

# l=["apple","banana","orange","grape","banana"]
# print(rem(l,"na"))

#-----------------------problem 10---------------------------

def multi(n):
    for i in range(1,11):
        print(f"{n} x {i} = {n*i}")
multi(5)
    