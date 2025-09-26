"""#local variable -with in function
#global variable --entire the program
a=10#global variable
def f():
    a=5   #local variable
    print("the a value inside the function:",a)
f()
print("the a vaue outside the function:",a)"""

"""a=10
def ban():
    global a
    a=15# in this case both lv and gv both are changed
    print('the a value is :',a)
ban()
print('the a value outside the function:',a)"""

a=10
def ind():
    x=globals()['a']
    print("the a value inside the function is:",a)
    globals()['a']=30
ind()
print("the a value outside the function:",a)

