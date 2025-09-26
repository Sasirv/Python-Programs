#armstrong number or not
#1234 -->4digits ==>1**4+2**4+....=1234 then it is a armstrong number otherwise not a armstrong number
#1+16+81+256=354

n=int(input("enter the number:"))
t=n
c=0
while(n!=0):
    c=c+1
    n=n//10
print("the no of digits is",c)
n=t
sum=0
while(n!=0):
    rem=n%10
    sum=sum+rem**c
    n=n//10
if(t==sum):
    print(t,"is an armstrong number")
else:
    print(t,"is not an armstrong number")
