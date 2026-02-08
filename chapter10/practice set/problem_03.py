# Create a class with a class attribute a; create an object from it and set ‘a’ 
# directly using ‘object.a = 0’. Does this change the class attribute? 

class Bazinga:
    a = "Class attribute"

ob = Bazinga()

# print(ob.a) is equivalent to print(Bazinga.a)
print(ob.a) # prints the class attribute bcoz instance attribute is not present

ob.a = 0 # instance attribute is set

print(ob.a) # prints the instance attribute bcoz instance attribute is present 

print(Bazinga.a) # prints the class attribute as the ob.a = 0 does not change the value of class attribute but defines its own differnt value for the attribute


'''
IT DOES NOT CHANGE THE CLASS ATTRIBUTE, IT JUST MAKES AN INTANCE ATTRIBUTE WITH A DIFFERENT VALUE.
Python first checks the instance namespace, and if the attribute is not found, it then checks the class namespace. Python gives preference to instance attribute when we call an attribute using the object but when we use the class to call the class attribute it will show the actual value of the attribute that was set directly inside the class. 

Assigning object.attribute = value creates or updates an instance attribute and does not modify the class attribute.'''

