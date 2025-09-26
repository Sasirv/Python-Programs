#DATA ABSTRACTION
# ACCESS SPECIFIRES AND MODIFIERS
# THREE TYPES PUBLIC, PROTECTED, PRIVATE
# PUBLIC : IN members oof a cls that are easily accessible from any part of the program
# PROTECTED : in members of a class that are declared as protected are only accesssible to a class derived from it
# PRIVATE : In membersof a class that are declared as private only accessiblewith in the class

# example
# public --- marriage
# protected --- engagement _proted  or _m1(protected)
# private --- divorce or pelli chupulu __private var or __m1

class A:
    __k=10
    def __m1(self): #private instance method
        print("HI")
ob=A()
print(ob._A__k)
ob._A__m1()

#name mangling : we can accees the private members of the class
#outside the class


