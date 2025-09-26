#indirect support of method overloading
 #default parametrs and variable length used
class Student:
    def add(self,a=None,b=None,c=None):# default value None
        sum=0
        if a!=None and b!=None and c!=None:
            sum=a+b+c
        elif(a!=None and b!=None):
            sum=a+b
        else:
            sum=a
        return sum
s1=Student()
print(s1.add(1,2,3))#6
print(s1.add(10,20))#30
print(s1.add(100))#100
print(s1.add())#None
print(s1.add(1,0,1))#2
        
