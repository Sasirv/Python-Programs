#write a pyrhon program to reverse the given number
#123==321
n=int(input("enter n value:"))#123
rev=0
while(n!=0):    #true
    rem=n%10    #123%10-->3  #12%10-->2 #1%10-->1
    rev=rev*10+rem #0*10+3-->3 #)*10+2   #0*10+1
    n=n//10    #123//10-->12 #12//10-->1  #1//10 5-->0
print("The rev is",rev)
    
