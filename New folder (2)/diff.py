n=map(int,input().spilt())
a=list(map(int,input().split()))[:n]
b=[]
for i in range(n-1):
    c=abs(a[i]-a[i+1])
    b.append(c)
print(sum(b))

    
