n=int(input("enter the no of row:"))
k=65
for i in range(n):
    for j in range(n-1):
        print(chr(k),end=" ")
        k=k+1
    print()


        
    '''n=int(input("enter the no of rows:"))
k=65
for i in range(n):
    for j in range(n-i):
        print(chr(k),end=" ")
        k=k+1
    print()'''
