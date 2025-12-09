class employee:  #parent class 
        name="Ganesh"
        company="GOOGLE"
        def fun(self):
            print(f"my name is {self.name} and i am work at {self.company}")
   
   
class salary(employee):  # child class
    salary=1200000
    def money(self):
        print(f"my salary is {self.salary}")
class human(salary):  # child of salary class 
        car="scorpio"
        def man(self):
            print(f"my name is {self.name} my salary is {self.salary} my car name is {self.car}")

a=human()
a.man()            
            