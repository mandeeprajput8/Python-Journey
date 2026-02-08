# . Create a class (2-D vector) and use it to create another class representing a 3-D 
# vector. 

class Vector2D:
    def __init__(self, i, j):
        self.i = i
        self.j = j

    def show_2d(self):
        print(f"The 2D vector is: {self.i}i + {self.j}j")

class Vector3D(Vector2D):
    def __init__(self,i, j, k):
        super().__init__(i, j) # With the help of the super() keyword we called the __init__ constructor of the parent class Vector2D in our child class Vector3D

        self.k = k # we will set only the k vector and fetch the i and j vectors from the parent class
    
    def show_3D(self):
        print(f"The 2D vector is: {self.i}i + {self.j}j + {self.k}k")

a = Vector2D(4,5)
b = Vector3D(10,5,6)

a.show_2d()
b.show_3D()





