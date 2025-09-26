# search() -->

import re
str="RAJA VENKATA SASI KIRAN"
str1="123453241"
x=re.search("SASI",str)
print(x)
print(x.start())
print(x.end())
print(x.span())
x=re.search("RAJESH",str)
print(x)
x=re.search("1",str1)
print(x)

#this method returns none pr a matching object
# it internally consists of three methods 1) start 2) end and 3) span
# start() match starting
#end() match ending
# span(): it returns tuple
