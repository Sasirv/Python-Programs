#nested class
class student:
    def __init__(self,a):
        self.a=a
    def display(self):
        print(self.a)
    class laptop:
        def __init__(self,b):
            self.b=b
        def show(self):
            print(self.b)
ob=student(10)
ob.display()
l1=ob.laptop("ASUS")
l1.show()#error
#how to create object for inner clss
#1. first to create object for outer class
#to create an object for the inner class using the object of outer class

l1=student.laptop("ASUS")  # second type
l1.show()

