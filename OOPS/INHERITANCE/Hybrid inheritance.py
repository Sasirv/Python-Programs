#combined more than two inheritance is know as
#hybrid inheritance

class School:
    def m1(self):
        print("HI")
class Teacher1(School):
    def m2(self):
        print("HOW")
class Teacher2(School):
    def m3(self):
        print("I AM FINE")
class Student1(Teacher1,Teacher2):
    def m4(self):
        print("WELCOME")
ob=Student1()
ob.m1()
ob.m2()
ob.m3()
ob.m4()
