#Polymorphism
# class complex:
#     def __init__(self, real, imag):
#         self.real = real
#         self.imag = imag
    
#     def get_output(self):
#         print(f"{self.real} + {self.imag}i")

#     def __add__(self, other):
#         numimag = self.real + other.real
#         numreal = self.imag + other.imag    
#         return complex(numimag, numreal)
    
# c1 = complex(2, 3)
# c2 = complex(4, 5)
# c3 = c1 + c2
# c3.get_output()

#define a circle class to create a circle with radius r using the constructor
#define area() method of the class which calculate the area of circle
class Circle:
    def __init__(self,r):
        self.r = r
    def display(self):
        print(f"radius of circle = {self.r}")
    def area(self):
        area = 3.14 * (self.r)**2
        print(f"area of circle {area}")
    def perimeter(self):
        perimeter = 2 * 3.14 * (self.r)**2
        print(f"perimeter of circle {perimeter} ")
c = Circle(12)
c.display()
c.perimeter()
c.area()

#define employeee class with attributes role,department,and ssalary. this class also has a showdetails() method
# class employee:
#     def __init__(self, role, department, salary):
#         self.role =  role
#         self.department = department
#         self.salary = salary
#     def __get_details__(self):
#             print(f"role : {self.role}")
#             print(f"department :{self.department}")
#             print(f"salary is :{self.salary}")
# e1 = employee("software Engineer", "IT", 6000)
# e1.__get_details__()


#define engineer class that inhertis property from employees and has additional attributes name and age
class Employee:
    def __init__(self,role, department, salary):
        self.role =  role
        self.department = department
        self.salary = salary


    def get_details(self):
            print(f"role : {self.role}")
            print(f"department :{self.department}")
            print(f"salary is :{self.salary}")


class Engineer(Employee):
    def __init__(self,name, age, role, department, salary):
        super().__init__(role, department, salary)
        self.name= name
        self.age= age

    def get_Engineer_detail(self):
        print(f"name : {self.name}")
        print(f"age :{self.age}")
        super().get_details()

e1 = Engineer("Mrunal", 20, "software Engineer", "IT", 6000)
e1.get_Engineer_detail()
    
        