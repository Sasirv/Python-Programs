try:
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    c=a//b
    print("The result is :",c)
    list1=[1,2,3,4,5]
    ind=int(input("enter the index no:"))
    print(list1[ind])
except ZeroDivisionError:
    print("The b value cannot be zero")
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    c=a//b
    print(c)
    
except IndexError:
    print("Wrong index")
