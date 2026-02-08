#  Write __str__() method to print the vector as follows: 
# 7i + 8j +10k 
# Assume vector of dimension 3 for this problem. 

# since we are dealing with vectors, __str__ wont change anything, the result would appear the way we manipulate it in the add and the mul dunder methods

class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    
    def __add__(self, other): # creates a symbol meaning for '+'
        result = f"{self.x + other.x}i + {self.y + other.y}j + {self.z + other.z}k"
        return result
    
    def __mul__(self, other): # creates a symbol meaning for '*'
        result = self.x * other.x + self.y * other.y + self.z * other.z
        return result
    
    def __str__(self):
        return f"{self.x}i + {self.y}j + {self.z}k"

v1 = Vector(1,2,3)
v2 = Vector(4,5,6)
v3 = Vector(10,12,14)

print(f"The answer for vector addition is: {v1+v2}") # (5,7,9)
print(f"The answer for vector dot product is: {v1*v2}") # 32
print(f"The answer for vector dot product is: {v1+v3}") # (11,14,17)
print(f"The answer for vector dot product is: {v1*v3}") # 76


    

        
        

