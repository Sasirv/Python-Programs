"""FIZZ BUZZ if n is divisible by both 3 and 5 display FIZZ BUZZ ,only divisible by 3 print FIZZ and only divisible  by 5 print BUZZ if not diviible by both display i""" 

n=int(input("enter the n value:"))
l=[]
for i in range(1,n+1):
    if i%3==0 and i%5==0:
        l.append("FIZZ BUZZ")
    elif i%3==0:
        l.append("FIZZ")
    elif i%5==0:
        l.append("BUZZ")
    else:
        l.append(str(i))
print(l)
