#harshad no or not
n=int(input("enter n value:"))
t=n
sum=0
while(n!=0):
    rem=n%10
    sum=sum+rem
    n=n//10
if(t%sum==0):
    print("it is a harshad no")
else:
    print("not a harshad number")

    
