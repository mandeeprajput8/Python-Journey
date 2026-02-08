class Employee: # creating class or creating a template
    language = "Python"
    salary = 1500000

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    #now in order for this to run without any error we need to pass a self parameter...right?
    # WRONG!, this particular function is not using any class attributes, so passing an entire object is not needed 
    # for such function we define the static method, which tells the compiler that the fucntion does not require any of the attributes so pass it without a self parameter

    @staticmethod # a decorator which tells the compiler that the function does not require a self parameter    

    def greet():
        print("Good morning user.")


mandeep = Employee() # creating object
mandeep.language = "JAVA"  # instance attribute

# print(mandeep.language, mandeep.salary) 
  
mandeep.greet()
mandeep.getInfo()