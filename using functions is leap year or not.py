#write a python prohram
# input : year
#o/p : trye or false
# if true leap year or false not a leap year

def is_leap(year):
    if(year%100!=0 and year%4==0):
        return True
    elif(year%100==0 and year%400==0):
        return True
    else:
        return False
n=int(input("Enter the Year:"))
a=is_leap(n)
print(a)
