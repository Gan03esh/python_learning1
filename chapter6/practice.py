#--------problem 1----------------------------------------------

# no1=int(input("Enter the no 1 :"))
# no2=int(input("Enter the no 2 :"))
# no3=int(input("Enter the no 3 :"))
# no4=int(input("Enter the no 4 :"))
# if(no1>no2 and no1>no3 and no1>no4):
#     print("NUmber 1 is greater :",no1)
# elif(no2>no1 and no2>no3 and no2>no4):
#     print("Number 2 is greater :",no2)
# elif(no3>no1 and no3>no2 and no3>no4):
#     print("Number 3 is greater :",no3)
# elif(no4>no1 and no4>no2 and no4>no3):
#     print("Number 4 is greater :",no4)
# print("thank You")

#--------problem 2----------------------------------------------

# marks1=int(input("Enter the marks of subject 1 :"))
# marks2=int(input("Enter the marks of subject 2 :"))
# marks3=int(input("Enter the marks of subject 3 :"))
# total=(100*(marks1+marks2+marks3))/300
# if(total>40 and marks1>=33 and marks2>=33 and marks3>=33):
#     print("you are pass :",total)
# else:
#     print("you are fail :",total)
# print("your subject1 marks :",marks1)
# print("your subject2 marks :",marks2)
# print("your subject3 marks :",marks3)
# print("thank You")

# --------problem 3----------------------------------------------

# s1="buy now"
# s2="pay now"
# s3="share your info"

# massage=input("Enter your comment :")
# if((s1 in massage) or (s2 in massage) or (s3 in massage)):
#     print("This is a spam comment")
# else:
#     print("This is not a spam comment")
# print("thank You")

# --------problem 4----------------------------------------------

# name=input("Enter the Username :")
# if(len(name)<10):
#     print("Username is below 10 character")
# else:
#     print("Username is above 10 character")
# print("thank You")

#---------problem 5----------------------------------------------
# list=["Ganesh","Shiv","Vishnu","Brahma","Krishna"]
# name=input("Enter the name :")
# if(name in list):
#     print("Your name is present in the list")
# else:
#     print("Your name is not present in the list")
# print("thank You")

#---------problem 6----------------------------------------------
# marks=int(input("Enter your marks :"))
# if(marks>=90):
#     print("Your grade is A+")   
# elif(marks>=80):
#     print("Your grade is A")
# elif(marks>=70):
#     print("Your grade is B+")
# elif(marks>=60):
#     print("Your grade is B")
# elif(marks>=50):
#     print("Your grade is C")
# elif(marks>=40):
#     print("Your grade is D")
# print("thank You")

#---------problem 7----------------------------------------------
post=input("Enter the post :")
if("ganesh" in post):
    print("Your are talking about Ganesh")
else:
    print("Your are not talking about Ganesh")
print("thank You")