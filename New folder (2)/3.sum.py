n=int(input())
a=list(map(int,input().split()))
b=[]
for i in a:
    if i not in b:
        i.append(b)
        print(i,end=" ")
    
