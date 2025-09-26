#iniut single level inheritance

class Parent:
    def __init__(self):
        print("HELLO WORLD")
class Child(Parent):
    def __init__(self):
        print("Python is every where") #child cls method over riding the parent cld meth
S1=Child()
