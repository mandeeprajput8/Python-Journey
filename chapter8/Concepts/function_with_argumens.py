#declaring argument inside the function name and feeding it value outside the function

#1st method
def greet(name):
    print("Hello love, " + name) #either concatenate or use f strings 
greet("Mandeep")
greet("Anamika")

#2nd method 
def goodDay(name1, ending): #you can also add multiple arguments in all methods
    gd= "Good day, " + name1 
    print(ending)
    return gd #return the value stored in gd, to a variable that calls this function

a=goodDay("Apeksha", "Thank you.")
print(a) # a calls the function goodDay so the value stored in gd will be returned to a, with the name1 and ending parameters
b= goodDay("Kriti", "Thank you.")
print(b)







#default parameter values, assigning value to the parameter 
# why we do this?
# suppose that we didnt pass any value to the variable for the abover function then it will not print anything
# but we want to check whether our programming is working or not
# so we will pass a default value for the parameter that will get printed if no argument is passed  outside 
# the function 
def greet_two(name = "Stranger"):
    print("Hello Bitch ass nigga," + name)

greet_two()
greet_two("Jhonny suiii")