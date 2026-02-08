'''We can easily overload operators in python to what we want
p1+p2 # p1.__add__(p2) 
p1-p2 # p1.__sub__(p2) 
p1*p2 # p1.__mul__(p2) 
p1/p2 # p1.__truediv__(p2) 
p1//p2 # p1.__floordiv__(p2) '''

class Operations:
    def __init__(self, n):
        self.n = n
    def __add__(self, num):
        return self.n + num.n

n= Operations(1)
m= Operations(5)

print(n + m) # originally if i were to run this line of code it would raise an error of unsupported operand type 
# and this is where the operator overloading comes into play, so we would define something as __add__ for performing operations like this as we did above and there is whole list of operations and how to overload them above 

'''str__() # used to set what gets displayed upon calling str(obj) 
 
__len__() # used to set what gets displayed upon calling.__len__() or len(obj)'''