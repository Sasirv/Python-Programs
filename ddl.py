class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.pervious=None
class doublelinkedlist:
    def __init__(self):
        self.head=None
        self.tail=None
    def append(self,data):
        newnode=node(data)
        if self.head is None:
            self.head=newnode
            self.tail=newnode
        else:
            self.tail.next=newnode
            newnode.previous=self.tail
            self.tail=newnode
    def forwardtavers(self):
        trav=self.head
        while trav!=none:
            print(self.data,end="")
            trav=trav.next
        print()
dll=doublelinkedlist()
dll.append(10)
dll.append(20)
dll.append(30)
dll.append(40)

        
        
