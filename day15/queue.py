#queue

#add 10 and 20 to the rear
#add 5 to the front
#Remove one element from the rear
#print the final deque

# from collections import deque
# queue = deque()
# queue.append(10)
# queue.append(20)
# queue.appendleft(5)
# queue.pop()
# print(queue)

#check if a given word is palindrome using a deque
# from collections import deque
# def is_palindrome(word):
#     dq = deque(word)
#     while len(dq) > 1:
#         if dq.popleft() != dq.pop():
#             return False
#     return True

# word = input("Enter a word: ")
# if is_palindrome(word):
#     print("Palindrome")
# else:
#     print("Not a palindrome")

#second type
from collections import deque
n = "Madam"
d = deque(n)

flag = False
print(d)
print(len(d))
while(len(d)>1):
    if d.pop() != d.popleft():
        flag = False
    else:
        flag = True
if flag == True :
    print("its a palindrome ")
else:
    print("Not a palindrome")