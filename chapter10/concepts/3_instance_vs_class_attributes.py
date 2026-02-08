# instance attribute is given preference over the class attribute. SO basically whenever looking for mandeep.attribute the program first checks whether the attribute present in Object and then checks for the class 

class Employee: # creating class or creating a template
    language = "Python"
    salary = 1500000
 
mandeep = Employee() # creating object
mandeep.language = "JAVA" # updating the class attribute "language" using the instance/object of class, and changing from Python to JAVA 
'''Now in this case, JAVA will be printed as instance attr is given more preference over the class attribute'''
print(mandeep.name, mandeep.language, mandeep.salary) # using object to fetch data from the class

