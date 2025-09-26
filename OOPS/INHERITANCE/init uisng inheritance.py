#init method using in inheritancee
# is used to intialize the instant variables (object varaiables)
class Student:
    def __init__(self):
        print("HELLO WORLD")
s=Student()

#init without parameters
#with parameters

class Student:
    def __init__(self,a):
        self.a=a
        print("HELLO WORLD",self.a)
s=Student(10)


