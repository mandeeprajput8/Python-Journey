# Write a class vector representing a vector of n dimensions. Overload the + and * 
# operator which calculates the sum and the dot(.) product of them. 

class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    
    def __add__(self, other): # creates a symbol meaning for '+'
        result = self.x + other.x, self.y + other.y, self.z + other.z
        return result
    
    def __mul__(self, other): # creates a symbol meaning for '*'
        # dot product is nothing but multiplying x coordinate of v1 to x coordinate of v2 and similarly for y and z and adding the them all together.
        result = self.x * other.x + self.y * other.y + self.z * other.z
        return result
    
    def __str__(self):
        return f"Vector({self.x}, {self.y}, {self.z})"

# defining vector values of the same dimension    
v1 = Vector(1,2,3)
v2 = Vector(4,5,6)
v3 = Vector(10,12,14)

print(f"The answer for vector addition is: {v1+v2}") # (5,7,9)
print(f"The answer for vector dot product is: {v1*v2}") # 32
print(f"The answer for vector dot product is: {v1+v3}") # (11,14,17)
print(f"The answer for vector dot product is: {v1*v3}") # 76


    

        
        

