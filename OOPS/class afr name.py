#class
class student():
    def __init__(self,age,name):
        self.age=age
        self.name=name
    def display(self):
            print("The student age is",self.age)
            print("The student name is",self.name)
p1=student(10,"sasi")
s2=student(28,"dilli")
p1.display()
s2.display()

