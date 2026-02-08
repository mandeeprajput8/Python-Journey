class Employee:
    def __init__(self):
        print("Constructor of Employee:")
    a=1

class Programmer(Employee):
    def __init__(self):
        print("Constructor of Programmer:")
    b=2

class Manager(Programmer):
    def __init__(self):
        super().__init__()
        print("Constructor of Manager:")
    c=3

# o1 = Employee()
# print(o1.a) 

# o2 = Programmer()
# print(o2.a, o2.b)

o3 = Manager()
print(o3.a,o3.b,o3.c)

'''The concept of super method is, well, quite tricky...
So consider that you have defined a constructor method for each of the class and for some child classes you want to call the constructor of their parent class, so generally all the methods and attributes that a class inherits from their parent automatically shows up when we call the function using class's object but thats not the case when u wish to call the constructor of the parent class with the help of child class object. so to tackle this problem the super() keyword comes in the picture. so we call the super keyword inside the function of child class by calling the constructor method of parent class, somewhat like this --> super().__init__() and then when u call the function of child class in the later stage of the program the super keyword also fetch the construtor of the parent class.

Methods and attributes of a parent class are automatically inherited by a child class. However, constructors are an exception. If a child class defines its own constructor, the parent class constructor is not called automatically. To explicitly invoke the parent class constructor from the child class, the super() keyword is used. Calling super().__init__() inside the child class constructor ensures that the parent class is properly initialized before executing the child class’s initialization logic.

We use super keyword when both, the parent and child class both have an __init__ constructor defined for themselves.

Now take a deep breathe and try to understand the situation again. CHEERS!! 
'''
