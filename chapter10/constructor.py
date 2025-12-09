class employee:  # This is a class creation
    name="Ganesh" # this is an class attribute
    lang="python"
    salry=500000
    # we can use the function into the class 
    
     # it is an static methon to use the function without an argument 
    def __init__(self, name,salry,language): # This is a constructor which we can call multiple things
        self.name=name
        self.salry=salry
        self.lang=language
        print("this is an dundermethon ")
    
    def fun(self): # Dunder Method which is call it self 
        print(f"the name is {self.name} and the salary is {self.salry}")
    
rohan=employee("Ganesh", 1300000, "java" )
print(rohan.name , rohan.salry , rohan.lang)
# rohan.fun()


