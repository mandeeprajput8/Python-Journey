'''We can raise custom exceptions using the ‘raise’ keyword in python.
We can raise error within our program, that is, if a program doesnt execute as per requirements due to some constraint, we then raise an error in our program which crashes the program giving the user/developer a warning that he has made a mistake and has rectify it
'''

a= int(input("Enter a number: "))
b= int(input("Enter a number: "))

if(b==0):
    raise ZeroDivisionError("Our program does not allow division with 0.")
else:
    print(f"The division of a/b is {a/b}")