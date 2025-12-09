class demo:
    name="Ganesh"
    salary=1200000
    def person(self):
        print(f"My name is {self.name} and my salary is {self.salary}")
a=demo()
a.person()

class view(demo):
    def yello(self):
        print("I like the yellow color")
a=demo()
b=view()
b.yello()

