#zip and unzipp in list
list1=['1','2','3']
list2=['a','b','c']
list3=zip(list1,list2)
list10=list(list3)
print(list10)
#unzipp
u=zip(*list10)
list4,list5=list(u)
print(list4)
print(list5)
