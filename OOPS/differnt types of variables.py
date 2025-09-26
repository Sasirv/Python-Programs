#different types of variables
#instance variables
#class or ststic variables
class student:
    collage="flm collage" #class variable is same for for all
    def __init__(self,rollno,name): #instance variables
        self.rollno=rollno
        self.name=name
s1=student(1,"kohli")  
s2=student(2,"virat")
print(s1.name)
print(s2.name)
print(student.collage)
print(s1.collage)
print(s2.collage)
student.collage="flm university"
print(s1.collage)
print(s2.collage)
print(student.collage)

