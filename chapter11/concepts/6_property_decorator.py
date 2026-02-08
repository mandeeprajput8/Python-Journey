'''property decorator (getter method) AND setter method'''

class Employee:
    a = 1
    @classmethod
    def show(cls):
        print(f"The class value of the attribute is {cls.a}\n")
    
    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    
    # method that runs without the users knowledge
    @name.setter 
    def name(self, value):
        self.fname = value.split(" ") [0] # split value when u first encounter " " and mark it as 0th index
        self.lname = value.split(" ") [1] # split value when u first encounter " " and mark it as 1st index

'''This is the concept of Encapsulation and Abstraction.
Encapsulation: We did a shit ton of work in the code and encapsulated it in a packet, here the packet is the class Employee. Implementation details have been encapsulated.
Abstraction: The user does'nt know about the extra work we are doing, he/she is just seeing the end result or the output. Implementation details are hidden from the user '''

e = Employee()

e.a = 26 # instance attribute

e.name = "Mandeep Singh"
print(e.name)


e.show()

class Khulasa:
    def khulasa(self):
        a = "Mandeep Singh"
        print(f"This is how the above property decorators does to the string:\n{a.split(" ")}")

k = Khulasa()
k.khulasa()