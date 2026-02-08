# Create a class ‘Employee’ and add salary and increment properties to it. 
# Write a method ‘salaryAfterIncrement’ method with a @property decorator with a setter 
# which changes the value of increment based on the salary. 

'''Revise this question once, tricky interesting and important'''

class Employee:
    salary = 235 # per day marketing sales depart. salary
    increment = 20 # 20% increment 

    @property # you can return anytype of value using the self parameter
    def salaryAfterIncrement(self):
        return (self.salary + self.salary * (self.increment/100))
    
    @salaryAfterIncrement.setter
    def salaryAfterIncrement(self, salary):

        '''new salary = old salary (1 + increment/100)
        ((new salary/old salary) -1)*100 = increment'''

        self.increment = ((salary/self.salary) - 1)*100 # multiplying it by 100 calculates the salary increase in %age



e = Employee()

# print(e.salaryAfterIncrement) # print the property decorator value

e.salaryAfterIncrement = 282

print(e.increment) # returns the value that we set using the salaryAfterIncrement 
# the setter method basically changes the increment property 