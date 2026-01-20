#check email format
email= input("Enter your email: ")
#if ((email.find("@")) != -1) and email.endwith(".com")):
if "@" in email and "." in email:
    print("Valid email")
else:
    print("Invalid email")

