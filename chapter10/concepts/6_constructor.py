class Employee:
    language = "Python"
    salary = 1500000

    def __init__(self, name, salary, language): # also known as dunder method which are automatically called. You can add multiple attributes here and then specify their values in the object by making instance variable
        self.name = name # name naam ka ek instance attribute bn gya
        self.salary = salary # --"          "--
        self.language = language # --"          "--
        print("I'm creating an object.")
        
    def getInfo(self):
        print(f"The language specialization of the employee is {self.language} and the salary is {self.salary}")

    @staticmethod
    def greet():
        print("Hello User!")

# now make instance attribute with the object 
mandeep = Employee("Mandeep Singh", 1500000, "Python & JAVA") 

mandeep.greet()
# mandeep.name= "Mandeep Singh" 
print(f"The name of the employee is: {mandeep.name}\nEarns: {mandeep.salary}\nSpecialized in programming languages: {mandeep.language}.")
 

