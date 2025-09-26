#python program to compare two objects
 class student:
     def __init__(self,a,b):
         self.a=a
         self.b=b
    def compare(self,other):
        if(self.a==other.a and self.b==other.b):
            print("Two objects are equal")
        else:
            print("Two objects are not equal")
s1=student(10,20)
s2=student(10,20)
s1.compare(s2)
