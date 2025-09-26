class NTR:# parent or super or base clss
    def m1(self):
        print("I am senior NTR")
    a=10
class Harikrishna(NTR):# child cls or derive dcls
    def m2(self):
        print("I am hari")
    b=20
class Jrntr(Harikrishna): #inherits both NTR and Harikrishna
    def m3(self):
        print("Amma thodu addam ga narikesta")
ob= Jrntr()
print(ob.a)
print(ob.b)
ob.m3()
ob.m1()
ob.m2()

