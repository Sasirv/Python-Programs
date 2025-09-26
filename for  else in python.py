list1=[1,2,3,4,5,6,7,9,67,56,7890]
flag=0
key=int(input("Enter the element to be searches:"))
for i in list1:
    if(i==key):
        flag=1
        break
if(flag==1):
    print("element found")
else:
    print("element not found")
        
