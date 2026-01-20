#file I/O

# myfile=open("demo.txt","r")
# data = myfile.read()
# print(data)
# myfile.close()
# myfile= open("demo.txt","w")
# myfile.write("Preety little baby ")
# myfile.write("saffire")
# myfile.close()

# to print specific line
# myfile=open("demo.txt","r")
# data = myfile.readline(20)
# print(data)
# myfile.close()

#Append
# myfile=open("demo.txt","a")
# myfile.write("\n im mrunal \n")
# myfile.write("\n im excited for tour \n")
# myfile.write("\n we are ready to go \n")
# print(myfile)
# myfile.close()

# #Remove
# import os
# os.remove("demo.txt")

#create a new file "practice.txt"
# myfile = open("practice.txt", "w")
# myfile.write("\nHi everyone.\n")
# myfile.write("\nWe are learning file handlingI/O.\n")
# myfile.write("\nusing Python.\n")
# myfile.write("I like programming in python.\n")
# print(myfile)
# myfile.close()

#by using function to replace python with javascript
# myfile=open("practice2.txt","r")
# data = myfile.read()
# myfile = open("practice2.txt", "w")
# myfile.write("\nHi everyone.\n")
# myfile.write("\nWe are learning file handlingI/O.\n")
# myfile.write("\nusing Python.\n")
# myfile.write("I like programming in python.\n")
# newdata=data.replace("python", "javascript")
# myfile.write(newdata)
# print(newdata)
# myfile.close()


#find the word learning 
myfile=open("practice2.txt","r")
data = myfile.read()
myfile = open("practice2.txt", "w")
myfile.write("\n Hi everyone.\n")
myfile.write("\n We are learning file handlingI/O.\n")
myfile.write("\n using Python.\n")
myfile.write("\n I like programming in python.\n")
newdata = data.find("learning")
print(newdata)
myfile.close()


