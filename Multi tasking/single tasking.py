# single tasking
class Geetha:

    def run(self):
        for i in range(5):
            print("The i value is",i)
class Seetha:
    def run(self):
        for j in range(5):
            print("The j value is",j)
g1=Geetha()
s1=Seetha()
g1.run()
s1.run()

#output:
'''The i value is 0
The i value is 1
The i value is 2
The i value is 3
The i value is 4
The j value is 0
The j value is 1
The j value is 2
The j value is 3
The j value is 4'''

