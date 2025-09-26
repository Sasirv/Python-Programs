#operator overloading
# + add 1+2===3
#+ operator between two strings ocncatanetaion pyth+on =python
# operator overloading means giving extended meaning beyond their predefined operational meaning



'''a=8
b=9
c=a+b
print(int.__add__(a,b))
print(int.__sub__(a,b))
print(int.__mul__(a,b))
print(int.__add__(a,b))# by internally magic method overtakes
d="PYTHON"
e="SASI"
print(str.__add__(d, e))'''

class Student:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __add__(self,other):
        a=self.a+other.a
        b=self.b+other.b
        s3=Student(a,b)
        return s3
s1=Student(10,20)
s2=Student(30,40)
s3=s1+s2
print(s3.a,s3.b)


#print(s1+s2) # unsupported operand type(s)b replace  '+' ---> __add__


