#A loop inside a loop is called as neste dloops n
#ex for inside for or while inside while examples
for i in range(0,2):
    print("I am inside inner for loop")
    for j in range(0,2):
        print("I am inner for loop")
        print("The i value is",i,"The value of j is",j)
