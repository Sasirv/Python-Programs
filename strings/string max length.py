s="east or west python is best"
l=list(s.split(" "))
max=0
for i in l:
    if max<len(i):
        max_element=i
        max=len(i)
print("The longest word in the string is ",max_element)
