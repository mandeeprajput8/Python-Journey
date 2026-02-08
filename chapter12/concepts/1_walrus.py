# using the walrus operator "=:" was introduced with Python 3.8, it kills two birds with one stone, meaning, allows you to assign values to variables as part of an expression, also known as the assignment operator

if (n:= len([1,2,3,4,5]))>3:
    print(f"The length of list is too big,i.e. {n}, expected length<=3")

# in this the example the variable "n" is assigned the value of len([1,2,3,4,5]) and then used for comaparing withtin the if statement.
# the walrus operator is a good practice and is used to reduce the lines of code


# if we were not to use the walrus operator, then we would first declare a variable n and then assign it the list of numbers, then find its length and then compare it in the if statement, which would in turn increase the number of lines in the code.