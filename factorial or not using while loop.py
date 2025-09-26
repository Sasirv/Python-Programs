#to find the factoria;l,of a given number
n=int(input("enter a number:"))
if(n<0):
    print("For negative numbers factorial is no defined")
else:
    if(n==0 or n==1):
        print("The factorial of ",n,"is",1)
    else:
        fact=1
        i=1
        while(i<=n):
            fact=fact*i
            i=i+1
        print("The factorial of",n,"is",fact)
5
