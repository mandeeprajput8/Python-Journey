#  Override the __len__() method on vector of problem 5 to display the dimension of the 
# vector.

class Vector:
    def __init__(self, list):
        self.list = list
    
    def __len__(self):
       return len(self.list)

# in case of variable length of the list we can simply make a list of vectors and print the lenght of the list
# otherwise if we are having a fixed dimension of vector then just return that number in the __len__ dunder method like 
# def __len__(self):
#      return 3

v1 = Vector([1,2,3])

print(len(v1)) 
'''gives error TypeError: 'NoneType' object cannot be interpreted as an integer
so now we will define a __len__ dunder method to make this command valid'''


    

        
        

