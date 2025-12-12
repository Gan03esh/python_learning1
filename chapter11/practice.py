#-----problem1--------------#

# define 2D vector and create the 3D vector into it 

# class TwoDvector:
#     def __init__(self,i,j):
#         self.i=i
#         self.j=j
    
#     def show(self):
#      print(f"The twoDvector is i={self.i} + j={self.j}")   
        
# class ThreeDvector(TwoDvector):
#     def __init__(self,i,j,k):
#         super().__init__(i,j)
#         self.k=k
        
#     def show(self):
#         print(f"the ThreeDvector is i={self.i} + j={self.j} + k={self.k}")
        
        
# a=TwoDvector(1,2)
# a.show()
# b=ThreeDvector(1,2,3)
# b.show()


#------problem2 -----------------#

# create the pet class from animal class and after crete the dog class from the pet class and give method bark to it 


# class Animal:
#     pass
        
# class pet(Animal):
        
#          pass 

# class Dog(pet):
#     def barks(self):
#      print("bow ! bow !")
     
# a=Dog()
# a.barks()   


#----------problem3 --------------#

# create the Employee class and also create the salary class and add the salary increment method 


# class Employee:
#     salary=50000
#     increment=20
    
#     @property
#     def AfterIncreamentSalary(self):
#           return (self.salary + self.salary *(self.increment/100))
      
#     @AfterIncreamentSalary.setter
#     def AfterIncreamentSalary(self,salary):
#         self.increment = ((salary/self.salary) -1)*100
 

# e=Employee()
# # print(e.AfterIncreamentSalary)  
# e.AfterIncreamentSalary=60000.0
# print(e.increment) 
      
#-----------------------problem 4 -----------------------------------#

# create the class name complex and add and multiply the complex numbers 


# class Complex:
#     def __init__(self,i,r):
#         self.r=r
#         self.i=i
        
#     def __add__(self,c2):
#         return Complex(self.r + c2.r ,  self.i + c2.i)
    
#     def __mul__(self,c2):
#         Real_Part= self.r*c2.r - self.i*c2.i
#         Imagine_Part= self.r*c2.i + self.i*c2.r 
#         return (Real_Part,Imagine_Part)       
#     def __str__(self):
#         return f"{self.r} + {self.i}i"
    
# c1=Complex(1,3)
# c2=Complex(4,5)
# print(c1 + c2)

# print(c1*c2)

#----------------problem5--------------#

# Write a class vector representing a vector of n dimension 
#Overloaded operators + and * Operators which calculates the sum and the dot(.) Product of them.add()

# class Vector:
#     def __init__(self,x,y,z):
#         self.x=x
#         self.y=y
#         self.z=z
        
#     def __add__(self,other):
#         result= Vector(self.x + other.x, self.y + other.y, self.z + other.z)
#         return result
#     def __mul__(self,other):
#         result= self.x* other.x + self.y * other.y + self.z * other.z
#         return result 
#     def __str__(self):
#         return f"Vector({self.x}, {self.y},{self.z})"
    
# v1=Vector(1,2,3)
# v2=Vector(4,5,6)
# v3=Vector(7,8,9) 

# print(v1 + v2)
# print(v1*v2)      

# print(v1+v3)
# print(v1+v3)

#----------------problem6 -------------------#

# class Vector:
#     def __init__(self,x,y,z):
#         self.x=x
#         self.y=y
#         self.z=z
        
#     def __add__(self,other):
#         result= Vector(self.x + other.x, self.y + other.y, self.z + other.z)
#         return result
#     def __mul__(self,other):
#         result= self.x* other.x + self.y * other.y + self.z * other.z
#         return result 
#     def __str__(self):
#         return f"Vector({self.x}i + {self.y}j + {self.z}k)"
    
# v1=Vector(1,2,3)
# v2=Vector(4,5,6)
# v3=Vector(7,8,9) 

# print(v1 + v2)
# print(v1*v2)      

# print(v1+v3)
# print(v1+v3)

#--------------------------------problem 7----------------------------------#

# class vector:
#     def __init__(self,l):
#         self.l=l
    
#     def __len__(self):
#         return len(self.l)
    
# v1=vector([1,2,3])
# print(len(v1))    