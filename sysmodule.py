import sys
x=[10,20,30] #1
y=x #2
ref=sys.getrefcount(x)
print(ref)
#set is a unordered un indexed unique element
#it is a mutable
#a frozen set is a immutable unlike set
#we cannot add remove and deos not modify the elements
s=frozenset(1,2,3,4,5,6)
print(s)
s.add(20)
print(s)


