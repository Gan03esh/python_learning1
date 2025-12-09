# super() is use for call the constructor of parent class

class employee():
    def __init__(self):
        print("i am the contstructor of the employee class :")
        
class student(employee):
    def __init__(self):
        print("i am the constrcutor of the student class :")
        
class teacher(student):
    def __init__(self):
        super().__init__()
        print("i am constructor of the teacher class :")
        
a=teacher()
