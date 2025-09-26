n=int(input("enter the no of rows:"))
k=int(input("enter value:"))
for i in range(n):
    for j in range(n-i):
        print(chr(k),end=" ")
        k=k+1
    print()

