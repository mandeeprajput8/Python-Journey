# global variable is a variable that can be used inside as well as outside a function
# the global keyword chanegs the global variable 
# global var can also be defined as a variable that has been defined outside a function
a = 10

def fun():
    global a # calling the global variable 
    a = 3 # updating its value
    print(a)

fun()
print(a)