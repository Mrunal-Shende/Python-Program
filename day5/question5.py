#accpt the list of student names and their marks as list of tuples
# mylist= []
# for i in range(3):
#     name = input("Enter the name of student: ")
#     marks = int(input("Enter the marks of student: "))
#     mytup =(name, marks)
#     mylist.append(mytup)
#     print(mylist)

#find th duplicate elements in the list
# duplicates = []
# for i in mylist:
#     if mylist.count(i) > 1 and i not in duplicates:
#         duplicates.append(i)
# print(duplicates)


#give an element that appear twice, only twice
mylist=[  1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6]
duplicates = []
for i in mylist:
    if mylist.count(i) == 2 and i not in duplicates:
        duplicates.append(i)
print(duplicates)













#how to take input from a line
# list1= list(map(int, input("Enter the numbers separated: ").split()))
# print(list1)









    