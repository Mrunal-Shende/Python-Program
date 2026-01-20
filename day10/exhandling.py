# print(2/0)
#
# try:
#     for i in range(5):
#         print(i)
# except Exception as e:
#     print(f"Invalid Input{e}")
#     print(e)

# #
# a="abc"
# try:
#     print(a[4])
# except Exception as e:
#     print(e)

#raise- a custom error
# age = 50
# if(age > 18 or age < 60):
#     raise BufferError("age not within the range")

#
try:
    
    a = int(input("Enter ="))
    for i in range(1,11):
        print(a*i)
except Exception as e:
    print(f"Invalid Input{e}")
    print(e)
else:
    print("code runs")
finally :
    print("It will be executed")




















