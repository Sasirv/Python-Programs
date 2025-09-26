list1=[1,2,3,4,5,6,7,9,67,56,7890]
key=int(input("Enter the element to be searches:"))
for i in list1:
    if(i==key):
        print("element found")
        break
else:
    print("element not found")
        

