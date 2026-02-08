# class Employee:
#     company = "MicroSoft"
    
#     def show(self):
#         print(f"The name of the employee is {self.name} and the salary is {self.salary}")

# class Programmer:
#     company = "Amazon"

#     def show(self):
#         print(f"The name of the employee is {self.name} and the salary is {self.salary}")
    
#     def showLang(self):
#         print(f"The employee name is {self.name} and they are good in {self.language} language.")



# a = Employee()
# b = Programmer()

# print(a.company, b.company)

'''Now suppose we wanted to use the functions of a class A for a class B 
one most common way of doing it wouldve been the stated above that is simply copying the function and it adds overhead for memory and the main problem with this is, suppose, that you are copying functions for a large amt of classses and in the future u wanna change something in those function, then u have to manually make changes to each one of those classes, which is error prone and will most definately lead to errors 

SO to tackle this we introduce the concept of inheritance
Inheritance is a scenario where a class (child class) inherits the attributes and methods of another class (parent or base class) and can update or expand or make changes to them.'''


class Employee:
    company = "MicroSoft"
    salary = 1200000
    def show(self):
        print(f"The name of the company is {self.company} and the salary offered is {self.salary}\n")

# the class Programmer inherits the class Employee, so basically while printing contents of class Programmer it will automatically print the content that is present in the Employee class as it has inherited the attributes and functions of parent class Employee and in the later stages of a project when we make any changes to the function of Employee class itt will also be reflected in the Programmer class as well

class Programmer(Employee):
    company = "Amazon"
    language = "JAVA"
    def showLang(self):
        print(f"The company name is {self.company} and preferred lang is {self.language} language.\n")

a = Employee()
b = Programmer()

b.show()
b.showLang()