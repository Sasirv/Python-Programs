#how to pass a function as a parameter in another function
def f(a,b):
    print("hi friends")
    return a+b
def aus(g,c,d):
    print("poya poya aus intiki poya")
    h=g(c,d)
    print("the result is:",h)
aus(f,10,20)
