# #swap two number wihtout a temporary variable
# a= 3
# b= 4
# a,b = b,a
# print(a,b)

# #calculate the area of rectangle
# length= 3
# breadth =4
# area = length*breadth
# print(area)

# #convert celsius to fahrenheit
# c = 25
# f = (c*9/5)+32
# print(f)

# #find square and cube
# num = 4
# print(num**2)
# print(num**3)

# #check if number is equal
# print(num == num)

#divisible by 3 and 5
# n= 15
# if n%3==0 and n%5==0:
#     print("Divisible")

#calculate the simple intrest
# p=1000
# r=50
# t=20
# si= (p*r*t)/100
# print(si)

#reverse the 3 digit number
# num = 234
# rev = 0
# while num!=0:
#     rev= rev *10 + num %10
#     num = num//10
# print(rev)

# #grade calculation
# grade = 50
# if grade >=75:
#     print("best")
# elif grade >=65:
#     print("better")
# elif grade >=40:
#     print("good")
# else:
#     print("fail")

#can three sides form a triangle
a=10
b=20
c=30
if a+b>c and a+c>b and b+c>a:
    print ("triangle")
else:
    print("not triangle")

#fibonacci series
n= 3
a=0
b=1
for _ in range (n):
    print(a)
    a,b =b,a + b

