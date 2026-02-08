class Employee: # creating class or creating a template
    language = "Python"
    salary = 1500000
    # here language and salary are both CLASS attributes as they directly belong to the class and can be updated later on by accessing it by the class with a dot notation with the attribute itself
 
mandeep = Employee() # creating object 
mandeep.name= "Mandeep Singh" #OBJECT attributes or instance attributes as it is outside the class
print(mandeep.name, mandeep.language, mandeep.salary) # using object to fetch data from the class
akriti = Employee()
akriti.name =  "Akriti Sinha" #object attributes or instance attributes as it is outside the class
print(akriti.name ,akriti.language, akriti.salary)

# here language and salary are both CLASS attributes as they directly belong to the class and name is an INSTANCE (object) attribute as they are defined using the objectsa and does not belong to the class directly
