#decorator is a function which takes another function
#add some fun ctioality to it and returns original functiion

#decorator

def display():
    print("HI friends how are u")
def harikrishna(display):
    def add_display():
        print("********************")
        display()
        print("********************")
    return add_display
a=harikrishna(display)
a()
        
    
