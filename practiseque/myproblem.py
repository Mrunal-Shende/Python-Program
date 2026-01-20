#basic questions of python

#Assign your name to variable and print it
# name ="Mrunal"
# print(name)

# #store your age in a variable and print its type
# age = 21
# print(type(age))

# #swap two numbers using a temporary variable
# a= 5
# b= 10
# temp = a
# a = b
# b = temp
# print(a,b)

# #Assign a float value and convert it int
# a = 5/10
# print(int(a))

# #create variables of all basic datatype
# a= 2 #int
# b= 3.14 #float
# c= "Mrunal" #str
# d= True #boolean
# e= None #nonedatatype
# print(type(a), type(b),type(c),type(d),type(e))

# #add two integers
# a= 10
# b= 20
# sum = a+b
# print(sum)

# #Modulus operator
# a= 5%3
# print(a)

# #Comparision Operator
# a = 10
# b= 20
# comp = a<b
# print(comp)

# #Even number using %
# a = int(input("Enter the number:"))
# if a % 2==0:
#     print("Even number")
# else:
#     print("Odd number")

#logical operator
# a = 2
# if a > 10 and a < 10:
#     print("okay")

#positive or negative
# num = 2
# if num >=0:
#     print("positive")
# else:
#     print("negative")

# #Even or odd
# num = 7
# if num %2==0:
#     print("Even")
# else:
#     print("odd")

# #Largest of two number
# num1= 5
# num2 = 9
# if num1 > num2:
#     print("largest number")
# else:
#     print("not an largest number")

# #leap year
# year = int(input("Enter the year:"))
# if (year %4==0 and year % 100!=0) or (year % 400!=0):
#     print("it is a leap year")
# else:
#     print("its not a leap year")

# #Eligible to vote
# age = 12
# if age >= 18:
#     print("eligible")
# else:
#     print("not eligible")

#print 1 to 10
# for i in range(1,11):
#  print(i)

# #sum of 1 to 10
# sum = 0
# for i in range(1,11):
#     sum +=i
#     print(sum)

# #Even number from 1 to 20
# for i in range(2,21,2):
#    print(i)

# #Multiplication table
# n= 5
# for i in range(1,11):
#    print(f"{n}x{i}={n*i}")

# #print character in string
# name = "Mruhnal" 
# for char in name:
#    print(name)

# #add two numbers
# def sum(a,b):
#    return a + b
# print(sum(4,5))

# #square of two number
# def square(a):
#    return  a**2
# print(square(5))

# #factorial
# def fact(n):
#    result = 1
#    for i in range(1, n+1):
#       result *=i
#       return result
# print(fact(5))

# #check prime number
# def is_prime(n):
#    if n<=1 :
#       return False
#    for i in range(2,n):
#       if n % i==0:
#          return False
#       return True
# print(is_prime(7))

# #function with default args
# def greet(name="mrunal"):
#    print("Hello",name)
# greet
# greet("Mrunal")

#reverse string
# string = "Mrunal"
# print(string[::-1])

# #count vowels
# name = "Education"
# count = sum(1 for i in name if i in 'aeiou')
# print(count)

# #palindrome check
# name = "madam"
# if name == name[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")

# #Uppercase and lowercase
# name = "mrunal"
# print(name.upper(), name.lower())

# #length wihtout len()
# str = "hydrabad"
# count = 0
# for _ in str:
#     count +=1
# print(count)

# #list of fruits
# fruits =["mango", "banana", "grapes", "orange"]
# print(fruits)

# #add and remove
# fruits =["mango", "banana", "grapes", "orange"]
# fruits.append("apple")
# fruits.remove("grapes")
# print(fruits)

# #sort list
# fruits =["mango", "banana", "grapes", "orange"]
# fruits.sort()
# print(fruits)

# #largest in list
# lst = [3, 5, 7, 1]
# print(max(lst))

# #print elemets using loops
# for item in [1,2,3,4,5]:
#     print(item)

##reverse number
num = input("Enter a original number: ")
rev_number = num[::-1]
print("Reversed number:", rev_number)

   

