#generator
# It is a function is defined by a normal function but
# whenever it needs to generate a value 
#

'''def fun():
    return 1
    return 2
    return 3
a=fun()
print(a)'''


#generator uses yield statement

def fun():
    yield 1
    yield 2
    yield 3
for i in fun():
    print(i)
'''a=fun()
print(a)'''

