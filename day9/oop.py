#oop
#class=  data, purpose
# class Student:
#     name = "Mrunal"
# s1 = Student()
# print(s1.name)

#methods are declare inside the class
# class Student:
#     name = "Mrunal"
#     def __init__(self):
#         print(self)
# s1 = Student()
# print(s1)

#constructor self
#__init__method
# class Student:
#     def __init__(self, name):
#         self.name = name
#         #print(f"object {s1.name}created")
# s1 = Student("Mrunal")
# print(f"s1 = {s1.name}")

# s2 = Student("khushi")
# print(f"s2 = {s2.name}")

#class and instance attributes
#delete keyword
# del s1.name
# class Student:
#     name = "Mrunal"
#     def __init__(self):
#       self.name = name  
# s1 = Student()
# del s1.name


#create student class that take names and marks of 3 student as args then create the method to print average
# class Student:
#     def __init__(self, name, mark1, mark2, mark3):
#         self.name = name
#         self.mark1 = mark1
#         self.mark2 = mark2
#         self.mark3 = mark3

#     def print_average(self):
#         avg = (self.mark1 + self.mark2 + self.mark3) / 3
#         print(f"{self.name}'s average marks: {avg}")

# s = Student("Mrunal", 85, 90, 95)
# s.print_average()

# s2 = Student ("khushi", 60, 40, 90)
# s2.print_average()

# s3 = Student ("Janvi", 90, 30, 80)
# s3.print_average()

#static methods
#methods that dont use the self parameter
class student:
    @staticmethod
    def teacher():
        print("Mrunal Shende")

