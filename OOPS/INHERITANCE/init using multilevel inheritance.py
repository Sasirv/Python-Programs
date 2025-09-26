class Parent:
    def __init__(self):
        print("HELLO WORLD")
class Child(Parent):
    def __init__(self):
        print("Python is every where")
class Superchild(Child):
    def __init__(self):
        print("python programming is a free source")
s1=Superchild()  #same methods usinf differnrt clses method overriding takes place
