a=int(input("enter a value:"))
if(a>=200000 and a<300000):
    print("pay 10% income tax to government")
elif(a>=300000 and a<500000):
    print("pay 20% income tax to government")
elif(a>=500000 and a<1500000):
    print("pay 30% income tax to government")
else:
    print("pay 40% income tax to government")
