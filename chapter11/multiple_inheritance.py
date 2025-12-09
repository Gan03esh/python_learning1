class employee:  #parent class 
        name="Ganesh"
        company="GOOGLE"
        def fun(self):
            print(f"my name is {self.name} and i am work at {self.company}")
   
   
class salary:  # parent class
    salary=1200000
    def money(self):
        print(f"my salary is {self.salary}")
        
class interview(employee,salary): # child class 
    city="Jalgon"
    def location(self):
        print(f"hello my name is {self.name}\n i am work at {self.company}\n my salary is {self.salary} my city is {self.city}")
        
a=interview()
a.location()
a.money()
a.fun()


            