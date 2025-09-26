#How to create a classs

class Student:
    a=10;
    def m1(self):
        print("hi")
s1=Student()
s2=Student()
print(id(s1))
print(id(s2))
print(s1.a)
print(s2.a)
s1.m1()
s2.m1()
# call the class name
print(Student.a)
Student.m1(s1)




#output  2799691906320
      #  2799691906368
