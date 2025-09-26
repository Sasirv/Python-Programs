n,k=map(int,input().split())
a=list(map(int,input().split()))[:n]#side by side input taken
#a=[int(input()) for i in range(n)] line by line input taken 
a.sort()
print(a)
print(a[k-1])
