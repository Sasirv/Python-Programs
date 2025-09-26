#rotate array by elements
n=int(input())
l=[int(i) for i in input().split()][:n]
k=int(input())
r=l[k:]+l[:k]
print(r)
