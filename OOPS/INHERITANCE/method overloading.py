#method overloading allows
# different methods to have same name but different signatures in a single class
# diifernt signature ex:
# def show(self):
# def show(self,a):

class A:
    def add(self,a,b):
        c=a+b
        print("THE SUM IS ",c)
    def add(self,a,b,c):
        d=a+b+c
        print("The sum is ",d)
ob=A()
#ob.add(10,20)
ob.add(10,20,30) #Python dose not allow direct overloading method 
