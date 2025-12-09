# for the opening the file and reading the data of file


# f=open("file.txt")  #for open file 
# data=f.read()      #for read the data of file 
# print(data)       # for print data of file 
# f.close()        # for close the file 


# for writing the file 

# st="hello good morning have a nice day "
# f=open("new.txt","w")  # for open the file in write mode
# f.write(st)
# f=open("new.txt")
# data=f.read()  # for read the data of file
# print(data)
# f.close()  # for close the file


# st="hey its a new file here "

# f=open("newfile.txt","w") # for open the file in write mode
# f.write(st)
# f=open("newfile.txt")

# data=f.readline()

# while(data!=""):
#     print(data)
#     data=f.readline()
# f.close()
# st=" the line is add "   
# f=open("newfile.txt","a")
# f.write(st)
# f=open("newfile.txt")
# data=f.read()
# print(data)
# f.close()

n=input("add line to file: ")
f=open("newfile.txt","a")
f.write(n)
f.write("\n")
print("line added successfully")
f.close()








