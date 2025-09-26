'''pattern problem TCS

12345
23451
34512
45123
51234'''
row =int(input("enter the row:"))
#row=row+1
for i in range(1,row+1):
    for j in range(i,row+1):
        print(j,end=" ")
    for k in range(1,i):
        print(k,end=" ")
    print()
