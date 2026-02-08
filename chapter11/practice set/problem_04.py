# Write a class ‘Complex’ to represent complex numbers, along with overloaded 
# operators ‘+’ and ‘*’ which adds and multiplies them. 

'''Complex numbers are like that has a real number and an imaginary number
Again a very interesting question.'''

'''
We are going to perfrom addition and multiplication of two different complex number
In complex numbers real part is added to the real part and the imaginary with the imaginary part and same logic follows for other arithematic operators'''

class Complex:
    def __init__(self, r, i):
        self.r = r
        self.i = i

    def __add__(self, c2):
        return Complex(self.r + c2.r, self.i + c2.i)

    def __mul__(self, c2):
        real = self.r * c2.r - self.i * c2.i
        imag = self.r * c2.i + self.i * c2.r
        return Complex(real, imag)

    def __str__(self):
        return f"{self.r} + {self.i}i"


c1 = Complex(1, 2)
c2 = Complex(3, 4)

print(c1 + c2)   # 4 + 6i
print(c1 * c2)   # -5 + 10i


'''when we dont add the __str__ dunder method the answer for the addition of complex number comes out to be something like this:
<__main__.Complex object at 0x000001D9CE418F50> '''

