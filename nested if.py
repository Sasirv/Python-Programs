#write a python program to verify given number is pos or neg or zero
n=int(input("enter a number:"))
if(n>=0):
    if(n>0):
        print(n,"is a positive number")
    else:
        print(n,"is equal to zero")
else:
    print(n,"is a negative number")
        
