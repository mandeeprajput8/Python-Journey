class Employee:
    a=1


class Programmer(Employee):
    b=2

class Manager(Programmer):
    c=3

o1 = Employee()
print(o1.a) # prints the value of a attribute 
# print(o1.b) # gives an error as there is no attribute b in the class Employee

# but since Programmer class has inherited the class Employee, and when we create an object for Programmer class it will be capable of printing both the values,i.e, a & b

o2 = Programmer()
print(o2.a, o2.b)

# and similarly since Manager class inherits the Programmer class, and when we create an object for Manager class, it will now be capable of printing all three values that are of a, b and c.

o3 = Manager()
print(o3.a,o3.b,o3.c)

# This is the magic of multilevel inheritance, it inherits the properties of the class, which inherited some property from another class
# so in this case the child class Programmer becomes the parent class for the child class Manager