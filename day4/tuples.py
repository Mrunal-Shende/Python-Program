#Tuples
# mytuple = (1, 2, 3, 4, 5, 6 ,6 ,6 ,6, 7, 8, 9, 10)
# print(mytuple.count(6))
# print(mytuple.index(3))

mytuple = ("a", "b", "c", "d")
print(mytuple.count("a"))
print(mytuple.index("c"))
#store the above value and sort
arr=[]
for i in mytuple:
    arr.append(i)
arr.sort()
print(arr)


