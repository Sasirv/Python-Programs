#pattern programs using nested loops
#rows-outer loop
#columns -inner loop
'''n=int(input("enter the no of rows:"))
k=65
for i in range(n):
    for j in range(n-i):
        print(chr(k),end=" ")
        k=k+1
    print()'''

'''n=int(input("enter the no of rows:"))
k=1
for i in range(n):
    for k in range(n):
        print(k+1,end=" ")
        k=k+1
    print()'''

12345
23451
34512
45123
51234

row =int(input("enter the row:"))
row=row+1
for i in range(1,row):
    for j in range(i,row):
        print(j,end=" ")
    for k in range(1,i):
        print(k,end=" ")
    print()
        
