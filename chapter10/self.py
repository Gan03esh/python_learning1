class employee:  # This is a class creation
    name="Ganesh" # this is an class attribute
    lang="python"
    salry=500000
    # we can use the function into the class 
    
    @staticmethod # it is an static methon to use the function without an argument 
    def fun():
        print(f"the name is and the salary is")
    
rohan=employee()
rohan.name="rohan"# This is an instance attribute
print(rohan.name,rohan.salry)
rohan.fun()