#Multiple inheritance
#more than one parent class
# a   b   c
# d(a,b,c) in java direct not allow by using interfacing

class A:
    def m1(self):
        print("HI")
class B:
    def m2(self):
        print("HOW are u")
class C:
    def m3(self):
        print("I am fine")
class D(A,B,C):
    pass

ob=D()
ob.m1()
ob.m2()
ob.m3()
