
class node:
    def __init__(self,data):
        self.data=data
        self.next=None

node1=node(5)
node2=node(10)
node3=node(20)
node4=node(30)

node1.next=node2
node2.next=node3
node3.next=node4

current=node1
while current:
    print(current.data,end="->")
    current=current.next
print(None)
