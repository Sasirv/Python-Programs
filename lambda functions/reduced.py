#reduce
from functools import reduce
n=[1,2,3,4,5]
r1=reduce(lambda a,b:a+b,n)
print(r1)
