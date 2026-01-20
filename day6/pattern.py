# pattern
# for i in range(3):
#     for j in range(3):
#         print("*", end=" ")
#     print()


# for row in range(5):
#     for stars in range(row+1):
#         print("*", end=" ")
#     print()


# a= int(input("Enter the number of rows: "))
# b= int(input("Enter the number of columns: "))
# for row in range(a):
#     for stars in range(row+1):
#         print("*", end=" ")
#     print()


#print 1
#      12
#      123
#      1234
# for row in range(5):
#     for col in range(row+1):
#         print(col+1, end="")
#     print()


#1
#22
#333
#4444
#55555
# for row in range(5):
#     for col in range(i+1):
#         print(row+1, end="")
#     print()


#A
#BBB
#CCC
#DDDD
#EEEEE
# string = "ABCDE"
# for row in range(0,len(string)):
#      for column in range(row+1):
#          print(string[row], end=" ")
#      print()


#A
#ABC
#ABCD
#ABCDE
# string = "ABCDE"
# for row in range(0,len(string)):
#      for column in range(row+1):
#          print(string[row], end=" ")
#      print()


#*****
#****
#***
#**
#*
# for row in range(5, 0, -1):
#      for col in range(row):
#          print("*", end="")
#          print()

#54321
#4321
#321
#21
#1
# for row in range(5, 0, -1):
#     for col in range(row, 0, -1):
#         print(col,end="")
#     print()

#55555
#4444
#333
#22
#1
# for row in range(5, 0, -1):
#     for col in range(row):
#         print(row, end="")
#     print()

#    5
#   44
#  333
# 2222
#11111
# n= 5
# for row in range(n, 0, -1):
#     for spaces in range(row-1, 0, -1):
#         print(" ", end="")
#     for str in range(n, row-spaces,-1):
#         print(row, end="")
#     print()

#*****
#*   *
#*   *
#*   *
#*****
# n = 5
# for row in range(n):
#     for col in range(n):
#         if row==0 or row==n-1 or col==0 or col==n-1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

#       5
#      45
#     345
#    2345
#   12345
# n = 5
# for row in range(n):
#     for col in range(n-row-1):
#         print(" ", end="")
#     for col in range(row+1, n+1):
#         print(col, end="")
#     print()


#*****
# ****
#  ***
#   **
#    *
# n = 5
# for row in range(n):
#     for col in range(row):
#         print(" ", end="")
#     for col in range(n-row):
#         print("*", end="")
#     print()
# n= 9
# for row in range(1,n+1):
#     for col in range(1,row):
#         print (" ",end="")
#     for col in range(1,n-row):
#         print("*", end="")
#     print()


#54321
# 4321
#  321   
#   21
#    1
# n = 5
# for row in range(n):
#     for col in range(row):
#         print(" ", end="")
#     for col in range(n-row, 0, -1):
#         print(col, end="")
#     print()


# 12345
#  1234
#   123
#    12
#     1
n = 5
for row in range(1,n):
    for col in range(row):
        print(" ", end="")
    for col in range(n-row):
        print(col, end="")
    print()


#11111
# 2222
#  333
#   44
#    5
# n= 5
# for row in range(1,n):
#     for col in range(row):
#         print (" ",end="")
#     for col in range(n-row):
#         print(row, end="")
#     print()
