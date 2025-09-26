#iterator
# iteator in python is an object that is used to iterate over iterable objects
# like lists, tuples, dictionaries.

'''list1=[1,2,3,4]
for i in list1:
    print()'''


num=[76,66,55,45]
it=iter(num)# iter converts num into iterator
print(it)
print(it.__next__())#76
print(it.__next__())#66
print(it.__next__())#55
#print(it.__next__())#45
#print(it.__next__())# error
print(next(it))
