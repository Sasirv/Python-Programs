#Exception handling
# three types of errors
#syntax errors
#logical errors
#run time errors

'''a=int(input("enter a value:"))
b=int(input("enetrr b value:"))
c=a//b
print(c)
#program all synbtaxes correct but you run time input
#ex: float or bool we get run time errors

#except handling
#try:--> entire program written #villan
#except:--> run time errors(issue written)# hero
#finally:---> what ever we want to execute # end '''

try:
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    c=a//b
    print("The reult is:",c)
except:
    print("you cant divide a number by zero")
finally:
    print("INDIA WILL WIN TODAY")

    #try,finally
    #try,except
    #try,finally,except
