class employee:  # This is a class creation
    name="Ganesh" # this is an class attribute
    lang="python"
    salry=500000
    # we can use the function into the class 
    
     # it is an static methon to use the function without an argument 
    def __init__(self):
        print("how are you :)")
    
    def fun(self): # Dunder Method which is call it self 
        print(f"the name is {self.name} and the salary is {self.salry}")
    
rohan=employee()
rohan.name="rohan"# This is an instance attribute
rohan.fun()
