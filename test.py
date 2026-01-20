#swap without third
a= 5
b= 10
a,b = b,a
print(a,b)

#three largest number using if else
first = second = third = float('-inf')
for n in num:
    if n > first:
        third = second
        second = first
        first = n
    elif n > second:
        third = second
        second = n
    elif n > third:
        third = n
print("Three largest numbers are:", first, second, third)


# datatype check


#leap year
year = 2005
if (year%4==0):
    print("leap year")
else :
    print("not a leap year")

#Grade (A,B,C, Fail)
grade = 80
if (grade > 35):
    print("Fail")
elif(grade > 50):
    print("C")
elif(grade >75):
    print("B")
elif(grade > 85):
    print("A")
else:
    print("not Attented")

#vowel or consonent
ch = input("Enter a character: ").lower()
if ch in {'a', 'e', 'i', 'o', 'u'}:
    print(f"{ch} is a vowel")
else:
    print(f"{ch} is a consonant")


#positive, negative, or zero
num = int(input("Enter a number: "))
if num > 0:
    print("Number is positive")
elif num < 0:
    print("Number is negative")
else:
    print("Number is zero")










