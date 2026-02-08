# Add a static method in problem 2, to greet the user with hello. 

class Calculator:
    def __init__(self, n):
        self.n = n
    def square(self):
        print(f"The square is: {self.n*self.n}")
    def cube(self):
        print(f"The cube is: {self.n*self.n*self.n}")
    def squareRoot(self):
        print(f"The square root is: {self.n**1/2}")
    @staticmethod
    def greet():
        print("Hello User, Wish you a very good morning!!!")

a = Calculator(10)
a.greet()
a.cube()
a.square()
a.squareRoot()