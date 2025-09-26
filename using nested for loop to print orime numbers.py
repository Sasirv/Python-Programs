a=int(input("enter the start value range:"))
b=int(input("enter the end  value range:"))
for i in range(a,b+1):
    for j in range(2,i):
        if(i%j==0):
            break
    else:
        print("The prime number is",i)
    
