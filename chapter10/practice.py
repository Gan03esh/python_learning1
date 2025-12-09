
#-----------problem1--------------------------

# write the name,salry and pincode of microsoft employee

# class employee:
#     company="microsoft"
    
#     def __init__(self,name,salary,pincode):
#         self.name=name
#         self.salary=salary
#         self.pincode=pincode
        
# g=employee("ganesh",4500000,425114)
# print(g.name,g.salary,g.pincode)


#--------------------problem2--------------------------------

# write the squareroot,square and cube of the number


# class calculator:
#     def __init__(self,n):
#         self.n=n
        
#     def square(self):
#         print(f"The square is {self.n*self.n}")
        
#     def squareroot(self):
#         print(f"The squareroot is {self.n**1/2}")
    
#     def cube(self):
#         print(f"The squareroot is {self.n*self.n*self.n}")
        
# a=calculator(5)
# a.square()
# a.squareroot()
# a.cube()

#--------------problem3----------------------------------

# can the class attribute is change

# class demo:
#     a=5 
    
# o=demo()
# print(o.a)
# o.a=1
# print(o.a)      

#--------------problem4-------------------------------

# write the greeting massage using the staticmethod 

# class calculator:
#     def __init__(self,n):
#         self.n=n
        
#     def square(self):
#         print(f"The square is {self.n*self.n}")
        
#     def squareroot(self):
#         print(f"The squareroot is {self.n**1/2}")
    
#     def cube(self):
#         print(f"The squareroot is {self.n*self.n*self.n}")
        
#     @staticmethod
#     def hello():
#         print("hello there")
    
# a=calculator(5)
# a.hello()
# a.square()
# a.squareroot()
# a.cube()

#---------------------problem5------------------------------

# check the train is booked for the bhusawal to mumbai with train no 4532
from random import randint
class train:
    def __init__(self,trainno):
        self.trainno=trainno
    def ticketbook(self,fro,to):
        print(f"The ticket is book with trainno : {self.trainno} from {fro} to {to}")
    
    def trainStetus(self,):
        print(f"The Train no {self.trainno} is running on time ")
        
    def Ticketconfirm(self, fro, to):
        print(f"the ticket is confirm in trainno : {self.trainno} from {fro} to {to} is {randint(222,5555)}")
        
t=train(4251)
t.ticketbook("Bhusawal" , "Mumbai")        
t.trainStetus()        
t.Ticketconfirm("Bhusawal" , "Mumbai")        
        