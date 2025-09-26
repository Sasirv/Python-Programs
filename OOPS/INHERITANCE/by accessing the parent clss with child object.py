class A:
    a=10
    def show(self):
        print("HI BABY")
class B(A):
    def show(self):
        super().show()
        print("The a value in the parent class is",super().a)
        print("I AM FINE")
ob=B()
ob.show()
print(ob.a)
#super() which is used to refer the parent immediate class
