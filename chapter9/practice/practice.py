# -------------------problem 1--------------

# with open("song.txt") as f:
    # poem=f.read()
    # if("twinkle" in poem):
    #     print("yes, 'twinkle' is present in the file")
    # else:
    #     print("no, 'twinkle' is not present in the file")
    
    
# -------------------problem 2--------------
'''
game function 
random number generation between 1 to 100
nantr file read karaychi kahi ch nasl tr zero print karaycha
nantr jo number generate jhala asel to int madhe file madhe write karaycha
nantr to number print karaycha 
jr to number highscore peksha jast asel tr highscore update karaycha


'''

# import random
# def game():
#     print("you are playing a game :")
#     score=random.randint(1,100)
#     with open("highscore.txt") as f:
#         highscore=f.read()
#         if(highscore!=""):
#             highscore=int(highscore)
#         else:
#             highscore=0
#         if(score>highscore):
#             with open("highscore.txt","w") as f:
#                 f.write(str(score))
#                 print("your new highscore is:",score)
#         else:
#                 print("your score is:",score)
#     return score
# game()   

# -------------------problem 3--------------

'''
now we have to generate a from 2 to 20
and we have to create the file of each table 

'''        

# def generate_table(n):
#     table=""
#     for i in range (1,11):
#         table+=f"{n} x {i} = {n*i}\n"
#         with open(f"table_of{n}.txt","w") as f:
#             f.write(table) 
# for i in range (2,21):
#     generate_table(i)   

# -------------------problem 4--------------

# Word="Donkey"  

# with open("donkey.txt") as f:
#     content=f.read()
#     newcontent=content.replace("Donkey","######")
    
# with open("donkey.txt","w") as f:
#     f.write(newcontent)              
            
# -------------------problem 5--------------


# words=["Apple", "Apricot" ,"Avocado", "Banana", "Blackberry" ,"Blueberry", "Cherry", "Coconut", "Cucumber" ]
# with open("donkey.txt") as f:
#     content=f.read()
# for words in words:
#     content=content.replace(words,"CHANGED")
    
# with open("donkey.txt","w") as f:
#     f.write(content)

# -------------------problem 6--------------

# with open("log.txt") as f:
#     content=f.read()
#     if("python" in content):
#         print("yes, 'python' is present in the file")
#     else:
#         print("no, 'python' is not present in the file")

# -------------------problem 7--------------

# with open("log.txt") as f:
#     lines= f.readlines()
    
# lineno=1
# for lines in lines:
#     if("python" in lines):
#         print(f"yes, 'python' is present at line no :{lineno} ")
#         break
#     lineno+=1
# else:
#     print("no, 'python' is not present in the file") 

# -------------------problem 8--------------

# with open("log.txt") as f:
#     content=f.read()
# with open("copylog.txt","w") as f:
#     f.write(content)

# -------------------problem 9--------------


# with open("log.txt") as f:
#     content1=f.read()
# with open("copylog.txt") as f:
#    content2= f.read()
    
# if(content1==content2):
#     print("files are identical")
# else:
#     print("files are not identical")

# -------------------problem 10--------------

# with open("copylog.txt","w") as f:
#    f.write("")
   
 # -------------------problem 11--------------  
 
# with open("log.txt") as f:
#     content=f.read()
# with open("copylog1.txt","w") as f:
#     f.write(content)

   
with open("old.txt") as f:
    content=f.read()
    
with open("old_new.txt") as f:
    new=f.read(content)