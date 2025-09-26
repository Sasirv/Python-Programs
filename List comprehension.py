#List comprehension is sa conside way of creating a
#list in python
#[expression for item in iterable if condition]

s=[x**2 for x in range(10)]
print(s)

s=[x**2 for x in range(10) if x%2==0]
print(s)
#two dimensional list
m=[[1,2,3],[4,5,6],[7,8,9]]
f=[num for r in m for num in r]
print(f)
#copy 
#using assignment
# copy() shallow copy
# deep copy()
#Assignment
list1=[1,2,3]
list2=list1
list1[0]=10
print(list1)
print(list2)
#shallow copy()
list1=[1,2,3]
list2=list1.copy()
list1[1]=20
print(id(list1))
print(id(list2))
print(list1)
print(list2)


list1=[1,2,3]
list2=list1
list1.append(4)
print(list1)
print(list2)

#in nested list copy the both lists same as asignment
list1=[[1,2,3],[4,5,6]]
list2=list1.copy()
list1[0][1]=20
print(list1)
print(list2)


#deep copy
# it has more restrictions
import copy
list1=[1,2,3]
list2=copy.deepcopy(list1)
list1[2]=30
print(list1)
print(list2)


import copy
list1=[[1,2,3],[4,5,6]]
list2=copy.deepcopy(list1)
list1[1]=30
print(list1)
print(list2)































