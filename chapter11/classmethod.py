#classmethod is use for the showing the result of class value instate of intance value 

class number:
    a=20 
    
class switch(number):
    @classmethod
    def call(self):
        print(f"The class value is {self.a}")
        
b=switch()
b. a=45
b.call()
