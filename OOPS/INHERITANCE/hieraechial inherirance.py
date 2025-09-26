# one base class
#multiple child classes
 # A
 # b  c  d
class A:
    def m1(self):
        print("hi")
class B(A):
    def m2(self):
        print("how")
class C(A):
    def m3(self):
        print("I am fine")
ob=B()
ob.m1()
ob.m2()
ob1=C()
ob1.m1()
ob1.m3()
ob1.m2()
