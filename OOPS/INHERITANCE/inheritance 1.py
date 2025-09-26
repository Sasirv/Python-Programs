#inheritance
#single level
#mutlple level
#multi level inheritance
#hierarchial
#hybrid
# single cls parent clss to child clsss

class NTR:# parent or super or base clss
    def m1(self):
        print("I am senior NTR")
    a=10
class Harikrishna(NTR):# child cls or derive dcls
    def m2(self):
        print("I am hari")
    b=20
ob=Harikrishna()
print(ob.a)
print(ob.b)
ob.m1()
ob.m2()
