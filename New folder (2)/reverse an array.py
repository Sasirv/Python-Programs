#Reverse an array
n=int(input())
a=[int(i) for i in input().split()][:n]
mid=n//2
temp=0
for i in range(mid):
    temp=a[i]
    a[i]=a[n-1-i]
    a[n-1-i]=temp
print(a)
