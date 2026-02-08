class Employee: # creating class or creating a template
    language = "Python"
    salary = 1500000

    def getInfo(self): # you can use any other name as well but it usually goes by 'self'
        print(f"The language is {self.language}. The salary is {self.salary}")
# here 'self' basically acts as the instance of the class and later on when calling this method you can directly write isntance.getInfo() intead of Employee.getInfo(instance)

mandeep = Employee() # creating object
mandeep.language = "JAVA"  # instance attribute

print(mandeep.language, mandeep.salary) 
  
mandeep.getInfo()  # same as Employee.getInfo(mandeep)
'''When we run "mandeep.getInfo()", an error occurs:
"TypeError: Employee.getInfo() takes 0 positional arguments but 1 was given"
This error occurs bcoz the above line of code is equivalent to 
Employee.getInfo(mandeep), and in this method call one argument is passed that is the object of the class "mandeep"
and when we run the first command the error occurs, now to fix this we introduce the concept of "self parameter"
which we pass as a parameter while making the function getInfo like --> def getInfo(self)
now when we again call the method with the object it will execute without giving any error
as it now contains the 1 argument it was missing earlier 
'''
# Employee.getInfo(mandeep)
