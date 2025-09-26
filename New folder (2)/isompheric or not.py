"""Given two strings are isompheric or not"""


s1=input()
s2=input()
def isomorphic(s1,s2):
    if len(s1)!=len(s2):
        return False
    return len(set(s1))==len(set(s2))==len(set(zip(s1,s2)))
if isomorphic(s1,s2):
    print(1)
    #print("isompheric")
else:
    print(0)
    #print("NOT isompheric")
