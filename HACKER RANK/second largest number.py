#write a python program to find the
#second largest number in the list

list1=[1,2,3,4,5,6,4,5456,567,33,9]
list2=list(set(list1))
list2.sort()
print(list2)
print("The second largest number is :",list2[-2])
    
