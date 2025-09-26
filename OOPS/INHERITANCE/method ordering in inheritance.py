
#Method ordering
class A:
    def m1(self):
        print("HI")
    s=10
class B:
    def m1(self):
        print("HOW are u")
    s=20
class D(B,A):
    def m3(self):
        print("GOOD")

ob=D()
ob.m1()
print(ob.s)

