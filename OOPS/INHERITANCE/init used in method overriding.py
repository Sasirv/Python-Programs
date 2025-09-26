#method oprdering

class A:
    def __init__(self):
        print("A")
class B:
    def __init__(self):
        print("b")
class C(A,B):
    def __init__(self):
        print("ALL IS WELL")
ss=C()
