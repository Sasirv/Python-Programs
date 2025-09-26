#fibanocci series using functions
def fib(start,stop): #10,20
    if(n==start):
        return start
    elif(n==stop):
        return stops
    else:
        return fib(n-start)+fib(n-stop)
start=int(input("enter no:"))
stop=int(input("enter no:"))
#num=int(input("enter no:"))
for j in range(start,stop-1,1):
    print(fib(j),end=" ")
