t=int(input())
for i in range(t):
    n=int(input())
    l=list(map(int,input().split()))[:n]
    check=0
    for k in range(n-1):
        if l[k]<=l[k+1]:
            pass
        else:
            print("No")
            check=1
            break
    if check==0:
        print("yes")
