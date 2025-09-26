from threading import *
from time import sleep
class Geetha(Thread):

    def run(self):
        for i in range(5):
            print("The i value is",i)
            print()
            sleep(0.01)
class Seetha(Thread):
    def run(self):
        for j in range(5):
            print("The j value is",j)
            print()
            sleep(0.001)
g1=Geetha()
s1=Seetha()
g1.start()
s1.start()
g1.join()
s1.join()
print("RAJA VENKATA SASI KIRAN")# start means thread (run method invoke)#
