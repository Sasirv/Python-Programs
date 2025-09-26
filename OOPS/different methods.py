#different types of methods
#instance method -- to access instance variables
#class method-------to access class variables
#static method------ to access static variables

#instance method
class student():
    def __init__(self,a,b): # s1 10 20
        self.a=a  # s1.a=10 s1.b=20
        self.b=b
    def display(self):
        print(self.a+self.b)
s1=student(10,20)

