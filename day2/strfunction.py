word= "lotus is White and Pink"
#ans= word.endswith("and Pink")
#ans=word.capitalize()
ans=word.count("i")
ans1=word.find("i")
ans2=word.index("i")
print(ans)
print(ans1)
print(ans2)


#check the name in uppercase, lowercase, or mixed case
word= input("Enter your Name: ")
if word==word.upper():
    print("Your name is in uppercase")
elif word== word.lower():
    print("Your name is not in lowercase")
else:
    print("Your name is in Mixedcase")



