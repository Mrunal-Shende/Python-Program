#child of 7: 2,6,5,11
#no of leaves: 4

#binary tree
# class Node:
#     def __init__(self, data):
#         self.node = data
#         self.left = None
#         self.right = None

# root = Node(2)
# root.left = Node(7)
# root.right = Node(5)

# root.left.left = Node(2)
# root.left.right = Node(6)

# root.left.right.left = Node(5)
# root.left.right.right = Node(11)

# root.right.right = Node(9)
# root.right.right.left = Node(4)

# #for preOrder traversal
# def preOrder_traversal(node):
#     if node:
#         print(node.node, end=" ")
#         preOrder_traversal(node.left)
#         preOrder_traversal(node.right)

# preOrder_traversal(f"preOrder{root}")

# for InOrder traversal
# class Node:
#     def __init__(self, data):
#         self.node = data
#         self.left = None
#         self.right = None
# root = Node(2)
# root.left = Node(7)
# root.right = Node(5)

# root.left.left = Node(2)
# root.left.right = Node(6)

# root.left.right.left = Node(5)
# root.left.right.right = Node(11)

# root.right.right = Node(9)
# root.right.right.left = Node(4)

# def InOrder_traversal(node):
#     if node:
#         InOrder_traversal(node.left)
#         print(node.node, end=" ")
#         InOrder_traversal(node.right)

# InOrder_traversal(f"InOrder{root}")

# for postOrder
# class Node:
#     def __init__(self, data):
#         self.node = data
#         self.left = None
#         self.right = None
# root = Node(2)
# root.left = Node(7)
# root.right = Node(5)

# root.left.left = Node(2)
# root.left.right = Node(6)

# root.left.right.left = Node(5)
# root.left.right.right = Node(11)

# root.right.right = Node(9)
# root.right.right.left = Node(4)

# def postOrder_traversal(node):
#     if node:
#         postOrder_traversal(node.left)
#         postOrder_traversal(node.right)
#         print(node.node, end=" ")

# postOrder_traversal(f"postOrder{root}")

