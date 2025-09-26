#palindrome or not
n=int(input("enter n value:"))
t=n
rev=0;
while(n>0):
    rem=n%10
    rev=rev*10+rem
    n=n//10
if(t==rev):
    print(t,"is a palindrome number")
else:
    print(t,"is not a palindrome number")
    
