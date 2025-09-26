
l=[1,3,-1,-3,5,3,6,7]
l1=[]
k=3
a=0
c=l[a]
max=0
for k in range(len(l)-k):
    for i in range(a,k):
        if c<l[a+1]:
            c=l[a+1]
    l1.append(c)
    a+=1
    k+=1
print(l1)
    
    
