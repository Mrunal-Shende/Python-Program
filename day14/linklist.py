
class node:
    def __init__(self,data):
        self.data = data
        self.next = None

node1 = node(12)
node2 = node(24)
node3 = node(20)

node1.next = node3
# node2.next = node3
node3.next = None 

head = node(1)
head.next = node1

# #for insertion on start
# nodemid = node(17)
# nodemid.next = node2
# node1.next = nodemid

# #for specific data
# node2.data
# print(node2)

# #for insertion in end
# nodeend = node(18)
# node3.next = nodeend
# nodeend.next = None

#for deletion 
# node1.next = node3
# node3.next = nodemid
# nodemid.next = None

currentable = head
print(currentable)

while currentable != None:
    print(currentable.data)
    currentable = currentable.next
