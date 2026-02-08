class Employee:
    company = "MicroSoft"
    salary = 1200000
    def show(self):
        print(f"The name of the company is {self.company} and the salary offered is {self.salary}\n")

class Coder:
    language = "Python"
    def printLanguages(self):
        print(f"Out of all the languages here is your language: {self.language}\n")

class Programmer(Employee, Coder):
    company = "Amazon"
    language = "JAVA"
    def showLang(self):
        print(f"The company name is {self.company} and preferred lang is {self.language} language.\n")

a = Employee()
b = Programmer()

# now using the object made for Programmer class we can call functions of all the classse that Programmer is inheriting.

b.show()
b.printLanguages()
b.showLang()