# 1. Create a class “Programmer” for storing information of few programmers 
# working at Microsoft. 

'''Basic version of the question.'''
class Programmer1:
    company = "MicroSoft"

    def __init__(self, name, salary, pin): # using __init__ contructor in your program is a good practice, it keeps in mind the concept of OOPs
        self.name = name
        self.salary = salary
        self.pin = pin

mandeep = Programmer1("Mandeep", 1500000, 412307)
print(mandeep.name, mandeep.salary, mandeep.pin, mandeep.company)
akriti = Programmer1("Akriti", 1000000, 411036)
print(akriti.name, akriti.salary, akriti.pin, akriti.company)


print("\n\n")

'''Advanced version of the same question'''
class Programmer2:
    company = "MicroSoft" #class attribute

    def __init__(self, name, language, salary, pincode): # dunder method to create attributes so that each programmer is a separate object
        self.name = name
        print("Welcome to MicroSoft!!")
        self.language = language
        self.salary = salary
        self.pincode = pincode
    
    def displayInfo(self):
        print(f"Name: {self.name}")
        print(f"Language: {self.language}")
        print(f"Salary: {self.salary}")
        print(f"Pincode: {self.pincode}")
        print(f"Company name: {Programmer2.company}")
        print()

n = int(input("Enter the no of programmers: "))
programmers = [] #empty list to append details of all the programmers

for i in range(1, n+1):
    name = input(f"Enter Name: ")
    language = input(f"Enter Language: ")
    salary = int(input(f"Enter Salary: "))
    pincode = int(input(f"Enter Pincode: "))
    print("\n")
    p = Programmer2(name, language, salary, pincode)
    programmers.append(p)

print("----Details of the programmers are as followed----")
for p in programmers:
    p.displayInfo()
