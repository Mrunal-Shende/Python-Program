# marks =80
# if marks >= 90 :
#     print("Grade: A")
# elif marks >= 80 :
#     print("Grade: B")
# elif marks >= 70 :
#     print("Grade: C")
# else:
#     print("Grade: D")


#check even or odd number printing odd number if even number is entered
# num = int(input("Enter a number: "))
# if (num % 2) == 0:
#     print(f"{num} is an even number.")
# else:
#     print(f"{num} is an odd number.")



# check username format
username = input("Enter your username: ")
if " " in username:
    print("Invalid username. Username must not contain spaces.")
elif len(username) < 5:
    print("Invalid username. Username must be at least 5 characters long.")
else:
    print("Valid username.")
