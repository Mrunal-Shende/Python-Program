# def maxtwo(x,y):
#     if x > y:
#         print(x)
#     else:
#         print(y)
# maxtwo(10,20)

# print the square of a number using lambda function
square = lambda x: x ** 2
print(square(5))

# you are given a list of numbers, use a lambda function with the map() function to double each number in the list
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)