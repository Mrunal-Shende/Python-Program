# Dictionary operations in Python
# Dictionary is a collection of key-value pairs

# mydict ={
#     "name" : "Mrunal",
#     "percentage" : 99.99,
#     "is_student" : True,
# }
# print(mydict)


# dict = {
#     "name" : "Mrunal",
#     "marks" : {
#         "Nodejs" :99,
#         "Python" : 100,
#         "Java" : 95
#     }
# }
# print(type(dict))

# store following word in dictionary
#table : piece of dictionary,line of fact and figures
# mydict = { 
#     "table" : "piece of dictionary", 
#     "cat" : "cat is small animal"
# }
# print(mydict["table"], mydict["cat"])


#WAP enter a marks from 3 students  from user and store in dictionary. start with empty set and add one by one
 
# stud1 = input("Enter the name ")
# stud2 = input("Enter the name ")
# stud3 = input("Enter the name ")
# m1 =  int(input("Enter the marks of student 3: ")) 
# m2 = int(input("Enter the marks of student 2: "))
# m3 = int(input("Enter the marks of student 3: ")) 

# marks = {
#         m1: stud1,
#         m2: stud2,
#         m3: stud3
#     }
# print = (marks)


#dictionary methods
#mydict.key()
#mydict.value()
#mydict. item()
#mydict.get("key")
#mtdict.update()

# stud1 = input("Enter the subject: ")
# stud2 = input("Enter the subject: ")
# stud3 = input("Enter the subject: ")
# m1 =  int(input("Enter the marks of student 1: ")) 
# m2 = int(input("Enter the marks of student 2: "))
# m3 = int(input("Enter the marks of student 3: ")) 

# mydict = {}
# mydict.update({stud1:m1}),
# mydict.update({stud2:m2}),
# mydict.update({stud3:m3}) 
# print(mydict)

# create a dictionary where the key is a number from 1-10 and the value is square of key
# mydict = {}
# for i in range(1,11):
#     num =i
#     sq=(i**2)
#     mydict.update({num: sq})
# print(mydict)


#evaluate the  frequency of word
text = "python is  great great programming language"
word = text.split()
freq = {}
for i in word:
    if word.count (i)==1:
        freq.update({i:1})
    else:
        frq=word.count(i)
        freq.update({i:frq})
print(freq)



