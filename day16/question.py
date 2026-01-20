##reverse number
# num = input("Enter a original number: ")
# rev_number = num[::-1]
# print("Reversed number:", rev_number)

#reverse the number
# num = 109
# rev = 0
# while num > 0:
#         num1 = num%10
#         rev = rev*10+num1
#         num = num//10
# print(f"revsered number is: {rev}")

#for negative number
# num = -109
# rev = 0
# value = 1 
# if num < 0:
#     value = -1
#     num = abs(num)

# while num > 0:
#     num1 = num % 10
#     rev = rev * 10 + num1
#     num = num // 10
# rev *= value
# print(f"reversed number is: {rev}")

# #find the string s and stored the index and character seperated by space
# #print mutated string
# # Store index and character separated by space
# str = "Mrunal" 
# r = list(str)
# r[2] ="c"
# string = ''.join(r)   
# print(string)

#given an array of integer nums and an integer target 
# return index of the two number 
# num = [2,7,15,11,5]
# target = 9
# for i in range(len(num)):
#     for j in range(i + 1, len(num)):
#         if num[i] + num[j] == target:
#             print(f"{i}, {j}")
        # else:
        #     print("not in idx")

            
# Efficient way to find two indices whose values sum to target, by using binary search
#using one loop
#second type
# mylist=[2,7,5,11,15,4,3]
# sorted_list=sorted(mylist)
# print("original:", mylist)
# print("sorted:", sorted_list)
# target=9
# start=0
# end=len(sorted_list)-1
# found = False

# while start < end:
#     summ = sorted_list[start] + sorted_list[end]
#     if (summ==target):
#         print(f"{sorted_list[start]} + {sorted_list[end]} = {summ}")
#         found = True
#         start += 1
#     elif(summ < target):
#         start+=1
#     else:
#         end-=1
# if not found:
#     print("not in idx")    

#same question by using (difference) methods(two sum)
# d =[1,3,4,6,8,32,1]
# target = 9
# start = 0
# end = len(d)-1
# dictionary = {}# take empty dictionary
# while end >=start: #it starts
#     if d[start] + d[end] == target: #checks whether the adddition is equal to target
#         dictionary[(d[start], d[end])] = (start, end)
#         start += 1
#         end -= 1
#     elif d[start] + d[end] < target:#if the addition is greater than target 
#         start += 1
#     else:
#         end -= 1
# print(dictionary)

# #by using difference method
# d = [1,3,4,6,8,32,1]
# target = 9
# dictionary ={}
# for i in range(len(d)):
#     dif = target - d[i]
#     if dif in dictionary:
#         print(f"pair found{dif},{d[i]}")
#         dictionary[d[i]] = i
        
        
#check if two strings are anagram
# str1 = "silent"
# str2 = "listen"
# # str1= "Hello"
# # str2= "hello"
# if len(str1) != len(str2):
#     print("False")
# else:
#     for num in str1:
#         if str1.count(num) != str2.count(num):
#             print("False")
#             break
#     else:
#         print("True")

#leap year with using function

# def is_leap(year):
#     leap = False
#     if (year % 4==0):
#         if(year%100==0):
#             if(year%400==0):
#                 leap= True
#             else:
#                 leap = False
#         else:
#             leap = True 
#     else:
#         leap = False      
#     return leap
# year = int(input("Enter the year: "))
# print(is_leap(year))

#leap year
# year = int(input("Enter the year:"))
# if (year %4==0 and year % 100!=0) or (year % 400!=0):
#     print("leap year")
# else:
#     print("not a leap year")

# {
#   "input": [
#     6,
#     "Alice",
#     50,
#     "Bob",
#     45.5,
#     "Charlie",
#     45.5,
#     "David",
#     55,
#     "Eve",
#     60,
#     "Frank",
#     50
# Find names with the second lowest score
list1= [
    ["Alice", 50],
    ["Bob", 45.5],
    ["Charlie", 45.5],
    ["David", 55],
    ["Eve", 60],
    ["Frank", 50]
]
print(list1)
scores = sorted({score for _, score in list1})
sec_lowest = scores[1]
for name, score in list1:
    if score == sec_lowest:
        print(name)





# data = [
#     "Alice", 50,
#     "Bob", 45.5,
#     "Charlie", 45.5,
#     "David", 55,
#     "Eve", 60,
#     "Frank", 50
# ]
# records = []
# for i in range(0, len(data), 2):
#     records.append([data[i], data[i+1]])
# scores = sorted(set(score for name, score in records))
# sec_lowest = scores[1]

# for name, score in records:
#     if score == sec_lowest:
#         print(name)







            








