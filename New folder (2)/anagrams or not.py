#two strings are anagrams or not

s1=input()
s2=input()
#print(str(sorted(s1)))
a=" ".join(sorted(s1))
b=" ".join(sorted(s2))
if a==b:
    print("True")
else:
    print("False")
