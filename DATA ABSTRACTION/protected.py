class A:
    _k=10
    def _m1(self): #private instance method
        print("HI")
class B(A):
    pass
ob=B()
print(ob._k)
ob._m1()
