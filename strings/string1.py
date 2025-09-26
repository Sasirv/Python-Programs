#string is a datstructure
#it is a immutable data structure
# it allows pos and negetive indexing
#immutable so we can change the entire string

s="python is the simplest programming language"
s="can i change the entire string"
s="sasi"
#print(s[::-1])# reverse a string-----
s="my love is gone"
print(reversed(s))# it shows address only so join method add then reverse a string
s="".join(reversed(s)) # reverse a string using reversed user defined function
print(s)
#casefold(): converts all characters into alower case-----
a="sasi HDE SASIKIRAN RAJA"
l=a.casefold()
print(l)
# center()
t="malli chepandi sir"
s=t.center(45,"*")
print(s)
#endswith() and startwith() this method returns true or false----
m="python if for fun"
print(m.endswith("n"))
print(m.endswith("h"))
print(m.startswith("p"))

#find()
m="python is simple language"
print(m.find("i"))# space also count i imdex
print(m.find("r")) #-1 o/p means not fiven in the element-----
# rfind() same element in the last-----
print(m.rfind("i"))
#count() it counts the no of times present in the element
print(m.count("a"))
#isalnum(): alphabets and numbers given it shows true
print(m.isalnum())
#isapha() only alphabets presents shows true otherwise false
s="sasi"
print(s.isalpha())
#isdigit() it shows true only digits are in as string otherwise false
print(s.isdigit())
#lstrip(): it resmoves the characters from left based on the arguments
#stringparameter.lstrip(chars)
s="   it is raining"
print(s.lstrip())# it will remove the leading white space character
print(s.lstrip("hi"))
print(s.lstrip("bye"))#no remove
print(s.rstrip("raining"))

#partition() : This method takes a string as parameter that
# seperates the string the first occurance of the string
s="while it is raining, i love is to eat ice cream"
print(s.partition("is"))

#rjust() :
#This method right alins the string upto a given width
#using a specified character

ex="east or west python is the best"
r=ex.rjust(50,"*")
print(r)
#replace()
s="I like programming"
print(s.replace('like','hate'))


















