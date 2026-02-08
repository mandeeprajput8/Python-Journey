# Write a class “Calculator” capable of finding square, cube and square root of a 
# number.

# the reason behind using the __init__  constructor excessively is to initialize the object attributes before hand even before the object creation itself so that the attributes are ready to use 

class Calculator:
    def __init__(self, n):
        self.n = n
    def square(self):
        print(f"The square is: {self.n*self.n}")
    def cube(self):
        print(f"The cube is: {self.n*self.n*self.n}")
    def squareRoot(self):
        print(f"The square root is: {self.n**1/2}")

a = Calculator(10)
a.cube()
a.square()
a.squareRoot()

'''
----------------------------NOTE-----------------------------
The __init__ method in Python is a constructor that is automatically invoked when an object of a class is created. It is used to initialize instance attributes of the object. Declaring instance variables inside the __init__ method is considered good practice because it ensures that every object is properly initialized, maintains consistency among objects, improves code readability and maintainability, and prevents runtime errors caused by missing attributes.'''



