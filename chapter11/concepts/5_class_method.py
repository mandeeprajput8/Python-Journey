class Employee:
    a = 1
    # when called using class Employee's object, will give preference to class value of the attribute a that is 1, even if an intance attribute has been defined 
    @classmethod
    def show(cls):
        print(f"The class value of the attribute is {cls.a}")

ob = Employee()

ob.a = 26 # instance attribute

ob.show()