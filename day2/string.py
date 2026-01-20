#string
#string are immutable

name= "Mrunal"

#staring substring
startingsub = name[0:4]
startingsub1 = name [:4]

print(startingsub)
print(startingsub1)

#Negative Indexing
#start from last(-1 to -length of string)
#3rd index by default 1(left or rright)
sub =name [-1:-7:-1]
print(sub)


#take a input from user and print it
name= input("Enter the  first number :")
print(len(name))
print(f"hello, {name}")


#check whether the first and last character of string are same
name= input("Enter the  first number :")
if  name[0]==name[-1]:
    print ("true")
else :
     print("false")


word= "lotus is white"
ans= word.endswith("and pink")
print(ans)
