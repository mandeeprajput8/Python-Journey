# Create a class ‘Pets’ from a class ‘Animals’ and further create a class ‘Dog’ from 
# ‘Pets’. Add a method ‘bark’ to class ‘Dog’.

# here our problem statement is explicitly mentioning the parent classes name, when its not then always keep your parent class singular as it is a good practice.
# like in this scenario intead of "Animals" we shouldve kept the class name as "Animal"

'''Here i have mentioned the concepts that are being used for this particular problem statement'''

class Animals:
    def __init__(self):
        print("Welcome to the Animals class, I am the Parent class for the subsequent child classes.\n")

class Pets(Animals):
    def __init__(self):
        super().__init__()
        print("This the Pets class and this class can contain different types of pets!\n")

class Dog(Pets):
    @staticmethod
    def bark():
        print("This is the child class Dog, whose parent class is Pets, whose parent class is Animals. This particular formation showcases the multilevel inhertiance.\n")
        print("This is the Dog class, and a dog BARKS!!!\nWOOF WOOF!!🐶\n")

b = Dog()
b.bark()