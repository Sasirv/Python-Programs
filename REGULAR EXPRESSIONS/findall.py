#regular expression
#It is a special sequence of characters that uses
#a search pattern to find a string or set of string.
#python provides a module called "re" which supports the
#use of regular expresssions in python.
# re contains so many functions ex:
#1) find all()--> it allows all non overlapping

import re
str="RAJA VENKATA SASI KIRAN"
x=re.findall("S",str) # it returns all non over lapping matches of pattern in string as alist of strings
print(len(x),x)

#the string scanned from left to right
#matches are returned in the order found

