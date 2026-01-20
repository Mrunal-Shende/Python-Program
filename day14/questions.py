
#create a linkedlist with the values 10,15,20,25,30 and print them
# class node:
#     def __init__(self,data):
#         self.data =  data
#         self.next = None

# node1 = node(10)
# node2 = node(15)
# node3 = node(20)
# node4 = node(25)
# node5 = node(30)

# head = node(1)
# head.next = node1

# node1.next = node2
# node2.next = node3
# node3.next = node4
# node4.next = node5
# node5.next = None

# currentable = head
# print(currentable)

# while currentable != None:
#     print(currentable.data, end = ";|")
#     currentable = currentable.next


#Insertion of node with value 7 between 15 and 10.
# class node:
#     def __init__(self,data):
#         self.data =  data
#         self.next = None

# node1 = node(10)
# node2 = node(15)
# node3 = node(20)
# node4 = node(25)
# node5 = node(30)

# head = node(1)
# head.next = node1

# node1.next = node2
# node2.next = node3
# node3.next = node4
# node4.next = node5
# node5.next = None

# nodemid = node(7)
# nodemid.next = node2
# node1.next = nodemid

# currentable = head
# print(currentable)

# while currentable != None:
#     print(currentable.data, end = ";|")
#     currentable = currentable.next

# #insert at begining
# class node:
#     def _init_(self,data):
#         self.data= data
#         self.next = None

# head = node(1)
# n2 = node(2)
# n3 = node(3)
# n4 = node(4)
# nMid = node(3)
# newHead= node(99)

# newHead.next = head
# head.next = n2
# nNew.next = n2
# n2.next = n3
# n3.next = nMid

# nMid = n4
# n4.next= None

# currentNode = head
# while currentNode != None:
#     print(currentNode.data,end="->")
#     currentNode = currentNode.next
#     print(None)

#Delete the 10 value node
# class node:
#     def __init__(self,data):
#         self.data =  data
#         self.next = None

# node1 = node(10)
# node2 = node(15)
# node3 = node(20)
# node4 = node(25)
# node5 = node(30)
# nodemid = node(19)

# head = node(1)
# head.next = node1

# node1.next = node2
# node2.next = node3
# node3.next = node4
# node4.next = node5
# node5.next = None

# head.next = node2
# node2.next = nodemid
# nodemid.next = None

# currentable = head
# print(currentable)

# while currentable != None:
#     print(currentable.data, end = ";|")
#     currentable = currentable.next


#stack
# class Stack:
#     def __init__(self):
#         self.items = []
    
#     def append_stack(self, data):
#         self.items.append(data)

#     def is_Empty(self):
#         return len(self.items) == 0
    
#     def peek_stack(self):
#         if not Stack.is_Empty(self):
#             return self.items[-1]
#         else:
#             print("Stack is empty")

#     def pop_stack(self):
#         if not Stack.is_Empty(self):
#             return self.items.pop()
#         else:
#             print("Stack is empty")

#     def display(self):
#         print(f"Stack: {self.items}")

# stk = Stack()

# stk.append_stack(12)
# stk.append_stack(24)
# stk.append_stack(39)
# stk.display()
# stk.pop_stack()
# stk.display()

#reverse the stack
class Stack:
    def __init__(self):
        self.items = []
    
    def append_stack(self, data):
        self.items.append(data)
    def reverse_stack(self):
        self.items.reverse()
    def display(self):
         print(f"Stack: {self.items}")
        
        
stk = Stack()
stk.append_stack(1)
stk.append_stack(2)
stk.append_stack(3)
stk.append_stack(4)
stk.append_stack(5)
stk.reverse_stack()
stk.display()